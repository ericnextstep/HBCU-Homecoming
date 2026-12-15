# Builds each edition folder as a full copy of the game with its own preview tags.
# Run after every change to index.html:  python3 make_editions.py
import re
B='https://ericnextstep.github.io/HBCU-Homecoming/'
E={'kappa':('kappa',"In the Kut: The Card Game",'Kappa Alpha Psi edition. Play your cards to run the Yard.','kappa'),
   'howard':('howard','Howard University: The Card Game','The Howard edition. Play your cards to run the Yard.','howard'),
   'tuskegee':('tuskegee','Tuskegee University: The Card Game','The Tuskegee edition. Play your cards to run the Yard.','tuskegee'),
   'gamecocks':('gamecocks','Spurs Up: The Gamecocks Card Game','The South Carolina edition. Play your cards to throw Spurs Up.','gamecocks'),
   'rutgers-law':('law',"The People's Electric: The Rutgers Law Card Game",'The Rutgers Law edition. Play your cards to win the case.','law'),
   'darnestown':('mustangs','Go Mustangs! The Darnestown Card Game','A Darnestown Elementary school spirit deck. Prototype, not for sale.','mustangs'),
   'lincoln':('lincoln','Lincoln University: The Card Game','The Lincoln University of Missouri edition. Unofficial prototype, not for sale.','lincoln'),
   'newburgh':('newburgh','Newburgh, New York: The Card Game','A Newburgh, NY city deck. Unofficial prototype, not for sale.','newburgh'),
   'law':('law',"The People's Electric: The Rutgers Law Card Game",'The Rutgers Law edition. Play your cards to win the case.','law')}
src=open('index.html').read()
a=src.index('<title>');b=src.index('\n',src.index('<meta name="twitter:image"'))
for folder,(deck,t,d,img) in E.items():
    meta=f'''<base href="../">
<title>{t}</title>
<meta name="description" content="{d}">
<meta property="og:type" content="website">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{d}">
<meta property="og:image" content="{B}art/og/{img}.jpg">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:url" content="{B}{folder}/">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{B}art/og/{img}.jpg">
<script>window.FORCE_DECK='{deck}';</script>'''
    if deck in('mustangs','lincoln','newburgh'):meta+='\n<meta name="robots" content="noindex">'
    out=src[:a]+meta+src[b:]
    if folder=='darnestown':
        from kidify import kidify,leftovers
        out=kidify(out);bad=leftovers(out)
        if bad:
            for x in bad[:40]:print('LEFTOVER',x)
            raise SystemExit(f'darnestown: {len(bad)} college/Greek words left')
    if folder=='tuskegee':
        for o,n in [('<meta name="apple-mobile-web-app-title" content="Homecoming">','<meta name="apple-mobile-web-app-title" content="Tuskegee">'),
                    ('<link rel="manifest" href="manifest.webmanifest">','<link rel="manifest" href="tuskegee/manifest.webmanifest">'),
                    ('<h1 class="wtitle wm"><span>HBCU</span><span>HOMECOMING</span></h1>','<h1 class="wtitle wm"><span>TUSKEGEE</span><span>UNIVERSITY</span></h1>'),
                    ('<div class="ihc wm"><span>HBCU</span><span>HOMECOMING</span></div>','<div class="ihc wm"><span>TUSKEGEE</span><span>UNIVERSITY</span></div>')]:
            assert out.count(o)==1,o
            out=out.replace(o,n)
        out=out.replace('/* VOICE: homecoming game night','/* VOICE: Tuskegee game night',1).replace('<meta name="theme-color" content="#1F2125">','<meta name="theme-color" content="#3A0A14">',1)
    if folder=='lincoln':
        for x,y in [('<meta name="apple-mobile-web-app-title" content="Homecoming">','<meta name="apple-mobile-web-app-title" content="Lincoln">'),
                    ('<link rel="manifest" href="manifest.webmanifest">','<link rel="manifest" href="lincoln/manifest.webmanifest">'),
                    ('<link rel="apple-touch-icon" href="icon-180.png">','<link rel="apple-touch-icon" href="lincoln/icon-180.png">'),
                    ('<link rel="icon" href="icon-192.png">','<link rel="icon" href="lincoln/icon-192.png">'),
                    ('<h1 class="wtitle wm"><span>HBCU</span><span>HOMECOMING</span></h1>','<h1 class="wtitle wm"><span>LINCOLN</span><span>UNIVERSITY</span></h1>'),
                    ('<div class="ihc wm"><span>HBCU</span><span>HOMECOMING</span></div>','<div class="ihc wm"><span>LINCOLN</span><span>UNIVERSITY</span></div>'),
                    ('<img src="art/hero2.jpg" alt="Marching band trumpet player">','<img src="art/lu_poster.jpg" alt="Lincoln Blue Tiger mark and LINCOLN wordmark">'),
                    ('<img class="iimg" id="iimg" src="art/hero2.jpg" alt="">','<img class="iimg" id="iimg" src="art/lu_poster.jpg" alt="">')]:
            assert out.count(x)==1,x
            out=out.replace(x,y)
        out=out.replace('/* VOICE: homecoming game night','/* VOICE: Lincoln game night',1).replace('<meta name="theme-color" content="#1F2125">','<meta name="theme-color" content="#14213D">',1)
    if folder=='newburgh':
        for x,y in [('<meta name="apple-mobile-web-app-title" content="Homecoming">','<meta name="apple-mobile-web-app-title" content="Newburgh">'),
                    ('<link rel="manifest" href="manifest.webmanifest">','<link rel="manifest" href="newburgh/manifest.webmanifest">'),
                    ('<link rel="apple-touch-icon" href="icon-180.png">','<link rel="apple-touch-icon" href="newburgh/icon-180.png">'),
                    ('<link rel="icon" href="icon-192.png">','<link rel="icon" href="newburgh/icon-192.png">'),
                    ('<h1 class="wtitle wm"><span>HBCU</span><span>HOMECOMING</span></h1>','<h1 class="wtitle wm"><span>NEWBURGH</span><span>NEW YORK</span></h1>'),
                    ('<div class="ihc wm"><span>HBCU</span><span>HOMECOMING</span></div>','<div class="ihc wm"><span>NEWBURGH</span><span>NEW YORK</span></div>'),
                    ('<img src="art/hero2.jpg" alt="Marching band trumpet player">','<img src="art/nb_poster.jpg" alt="Newburgh sunrise over the Hudson emblem">'),
                    ('<img class="iimg" id="iimg" src="art/hero2.jpg" alt="">','<img class="iimg" id="iimg" src="art/nb_poster.jpg" alt="">')]:
            assert out.count(x)==1,x
            out=out.replace(x,y)
        out=out.replace('/* VOICE: homecoming game night','/* VOICE: Newburgh game night',1).replace('<meta name="theme-color" content="#1F2125">','<meta name="theme-color" content="#0B2A6F">',1)
    import os;os.makedirs(folder,exist_ok=True)
    open(folder+'/index.html','w').write(out)
print('built',list(E))
