import time
from appPublic.log import debug, exception
from appPublic.uniqueID import getID
from sqlor.dbpools import DBPools
from ahserver.serverenv import ServerEnv
from aiohttp import (
	client,
	ClientSession
)
	
from ahserver.serverenv import ServerEnv
from sqlor.dbpools import DBPools

async def test_channels(channels,if_failed=None, if_ok=None):
	goodchannels = []
	badchannels = []
	env = ServerEnv()
	dbname = env.get_module_dbname('iptv')
	db = DBPools()
	async with db.sqlorContext(dbname) as sor:
		for c in channels:
			try:
				t1 = time.time()
				async with ClientSession() as sess:
					async with sess.get(c.url) as resp:
						debug(f'{resp.status=}, {type(resp.status)=}')
						if resp.status != 200:
							badchannels.append(c)
							if if_ok:
								t2 = time.time()
								c['channel_delay'] = t2 - t1
								await if_ok(sor, c)
						else:
							goodchannels.append(c)
							if if_failed:
								c['errorcode'] = resp.status
								await if_failed(sor, c)
			except Exception as e:
				debug(f'{c.url}, {e}')
				badchannels.append(c)
				if if_failed:
					await if_failed(sor, c)
		return goodchannels, badchannels

async def write_badchannel(sor, b):
	await sor.C('badchannels', {
		'id':getID(),
		'channelid': b.id,
		'errorcode': b.errorcode
	})
	sql = "update iptvchannels set del_flg='1' where id=${id}$"
	await sor.sqlExe(sql, {'id': b.id})

async def write_goodchannel(sor, b):
	sql = """insert into iptvchannels
(
	id,
	tv_group,
	tv_name,
	logo_url,
	url,
	media_type,
	download_date,
    del_flg
)
values
(
	${id}$,
	${tv_group}$,
	${tv_name}$,
	${logo_url}$,
	${url}$,
	${media_type}$,
	${download_date}$,
    '0'
)"""
	query = """select * from iptvchannels where url=${url}$"""
	q = await sor.sqlExe(query,{'url', b['url']})
	if len(q) == 0:
		r = copy(b)
		r['media_type'] = media_type
		r['id'] = getID()
		if not r.get('tv_group'):
			r['tv_group'] = r.get('group-title','')[:500]
		if not r.get('tv_name'):
			r['tv_name'] = r.get('name','')[:500]
		if not r.get('logo_url'):
			r['logo_url'] = r.get('tvg-logo',None)
		if r['logo_url'] and len(r['logo_url']) > 1000:
			r['logo_url'] = None
		if len(r['url']) >= 1000:
			return
		dt = datetime.now()
		r['download_date'] = '%d-%02d-%02d' % (dt.year,dt.month,dt.day)
		await sor.sqlExe(sql,r)

async def kickout_badchannels():
	db = DBPools()
	env = ServerEnv()
	dbname = env.get_module_dbname('iptv')
	channels = []
	async with db.sqlorContext(dbname) as sor:
		channels = await sor.R('iptvchannels', {'del_flg':'0'})
	good, bad2 = await test_channels(channels, if_failed=write_badchannel)
	debug(f'{len(good)=},{len(bad)}')
