import json
import os

from appPublic.worker import awaitify
from appPublic.jsonConfig import getConfig
from ahserver.serverenv import ServerEnv
from sqlor.dbpools import DBPools
from ahserver.webapp import webapp
from time import time
from appbase.init import load_appbase
from rbac.init import load_rbac
from iptv.init import load_iptv
from bricks_for_python.init import load_pybricks

def get_module_dbname(m):
	return 'iptvdb'

def init_func():
	g = ServerEnv()
	load_appbase()
	load_rbac()
	load_iptv()
	load_pybricks()
	g.get_module_dbname = get_module_dbname

if __name__ == '__main__':
    webapp(init_func)

