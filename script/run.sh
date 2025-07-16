#!/usr/bin/bash

$HOME/bin/killname /py/iptv/app/iptv.py
$HOME/py3/bin/python $HOME/py/iptv/app/iptv.py -w $HOME/py/iptv >$HOME/py/iptv/logs/stderr.log 2>&1 &
$HOME/py3/bin/python $HOME/py/iptv/app/iptv.py -w $HOME/py/iptv -p 10181 >>$HOME/py/iptv/logs/stderr.log 2>&1 &
exit 0
