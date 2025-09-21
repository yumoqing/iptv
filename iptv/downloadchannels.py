# url=https://m3uplaylist.download/free-iptv-m3u-playlists
# the m3u playlist from here

import sys
import os
import asyncio
from datetime import datetime
from appPublic.jsonConfig import getConfig
from appPublic.streamhttpclient import StreamHttpClient
from appPublic.uniqueID import getID
from appPublic.log import debug
from sqlor.dbpools import DBPools
from iptv import m3u
from iptv.m3u8test import test_channels, write_goodchannel

async def download(url):
	client = StreamHttpClient()
	bin = await client.request('GET', url)
	if bin is None:
		debug(f'request {url=} error')
		return None
	txt = bin.decode('utf-8')
	clist = m3u.m3uParser(txt)
	return clist


async def load_url_iptv(media_type,url, dbname):
	clist = await download(url)
	if clist:
		debug('%d channels' % len(goodchannels))
		good, bad = await test_channels(clist, if_ok=write_goodchannel)
		debug(f'{len(good)} new channels add {len(bad)} channels exists')
	else:
		debug(f'{url} return None')

if __name__ == '__main__':
	import sys
	if len(sys.argv) < 3:
		print('Usage:\n%s workdir m3u_playlist_url\n' % sys.argv[0])
		sys.exit(1)

	p = sys.argv[1]
	config = getConfig(p, {'workdir':p})
	DBPools(config.databases)
	dbname = 'iptvdb'
	media_type = 'iptv'
	if len(sys.argv) > 3:
		media_type = sys.argv[3]
	loop = asyncio.get_event_loop()
	loop.run_until_complete(load_url_iptv(media_type, sys.argv[2], dbname))

