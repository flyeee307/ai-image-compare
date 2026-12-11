#!/usr/bin/env python3
"""改過 public/index.html 的程式之後，部署前要先跑一次：python3 build.py
它會重新計算兩段內嵌程式的雜湊，更新頁面裡和 public/_headers 裡的安全規則（CSP）。
沒重跑的話，瀏覽器會擋下改過的程式，頁面會失效。"""
import base64, hashlib, os, re
here = os.path.dirname(os.path.abspath(__file__))
page = os.path.join(here, 'public', 'index.html')
s = open(page, encoding='utf8').read()
s = re.sub(r'<meta http-equiv="Content-Security-Policy"[^>]*>\n', '', s)
scripts = re.findall(r'<script>(.*?)</script>', s, flags=re.S)
hashes = ' '.join("'sha256-%s'" % base64.b64encode(hashlib.sha256(x.encode('utf8')).digest()).decode() for x in scripts)
csp = ("default-src 'none'; script-src %s; style-src 'unsafe-inline'; img-src blob: data:; "
       "base-uri 'none'; form-action 'none'" % hashes)
s = s.replace('<meta charset="utf-8">\n', '<meta charset="utf-8">\n<meta http-equiv="Content-Security-Policy" content="%s">\n' % csp, 1)
open(page, 'w', encoding='utf8').write(s)
open(os.path.join(here, 'public', '_headers'), 'w', encoding='utf8').write("""/*
  Content-Security-Policy: %s; frame-ancestors 'none'
  X-Content-Type-Options: nosniff
  Referrer-Policy: no-referrer
  X-Frame-Options: DENY
  Permissions-Policy: camera=(), microphone=(), geolocation=(), payment=(), usb=()
  Cross-Origin-Opener-Policy: same-origin
""" % csp)
print('完成：%d 段程式已更新雜湊' % len(scripts))
