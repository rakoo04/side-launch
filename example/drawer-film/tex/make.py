import json,subprocess
from pathlib import Path
from playwright.sync_api import sync_playwright
P=Path(__file__).parent; F='font-family:Avenir Next;-webkit-font-smoothing:antialiased;'
posts=(P/'posts.json'); X,IG=json.loads(posts.read_text())
card=lambda k,t,fs:f'<!doctype html><body style="margin:0;background:#fffdf8;{F}padding:104px 48px 40px;color:#17120d"><div style="font-weight:800;font-size:40px;color:#e2561a;margin-bottom:26px">{k}</div><div style="white-space:pre-wrap;font-weight:600;font-size:{fs}px;line-height:1.3">{t}</div>'
J={'note':(1000,620,f'<!doctype html><body style="margin:0;background:#fffaf0;{F}display:grid;place-items:center;height:620px;color:#17120d"><div style="font:700 88px/1.18 Bradley Hand,Noteworthy;padding:0 70px;text-align:center">open source this project with <span style="white-space:nowrap">side-launch</span></div>'),
'cardx':(800,1060,card('For X',X,36)),'cardi':(800,1060,card('For Instagram',IG,40))}
with sync_playwright() as p:
    b=p.chromium.launch()
    for n,(w,h,t) in J.items(): g=b.new_page(viewport={'width':w,'height':h},device_scale_factor=2); g.set_content(t); g.wait_for_timeout(200); g.screenshot(path=str(P/f'{n}.png')); g.close()
    b.close()
