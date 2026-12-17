# Turns the full game into the Darnestown elementary school build.
# The school deck ships only its own content: no college, Greek or Homecoming text, data or keys.
# Called by make_editions.py for the darnestown folder. Fails loudly if an anchor in index.html moves.
import re

CATS = [
 ('Mustang Pride', ['Mascot', 'School Colors', 'Spirit Day', 'Mustang Meeting', 'High Five', 'Go Mustangs!']),
 ('Mustang Strong', ['S · Safe', 'T · Trustworthy', 'R · Respectful', 'O · Own My Actions', 'N · Never Give Up', 'G · Grow Every Day']),
 ('Our School', ['Media Center', 'Cafeteria', 'Gym', 'Office', 'Health Room', 'Car Rider Hallway']),
 ('Recess & Specials', ['Art', 'Music', 'PE', 'Recess', 'Blacktop', 'Playground']),
 ('School Day', ['Morning Announcements', 'Bus Ride', 'Lunch', 'Line Leader', 'Homework', 'Dismissal']),
 ('Big Events', ['Field Day', 'Book Fair', 'Winter Concert', 'Spirit Week', 'Picture Day', 'Science Fair']),
 ('Learning', ['Reading', 'Math', 'Science', 'Spelling', 'Writing', 'Social Studies']),
]
SHORT = {'Mustang Pride': 'Pride', 'Mustang Strong': 'Strong', 'Our School': 'Our School', 'Recess & Specials': 'Specials',
         'School Day': 'School Day', 'Big Events': 'Events', 'Learning': 'Learning'}
DEFS = {
 'Mascot': 'The animal that stands for our school. Ours is the Mustang, a wild horse that is strong and fast.',
 'School Colors': 'Blue and yellow. You see them on shirts, signs and spirit days.',
 'Spirit Day': 'A day when everyone dresses up to show school pride, like wearing blue and yellow.',
 'Mustang Meeting': 'When the whole school gets together to cheer, celebrate and share news.',
 'High Five': 'Slapping hands with a friend to say "nice job!"',
 'Go Mustangs!': 'Our school cheer.',
 'S · Safe': 'S is for Safe. Keep yourself and others safe.',
 'T · Trustworthy': 'T is for Trustworthy. People can count on you to tell the truth and do what you say.',
 'R · Respectful': 'R is for Respectful. Treat people and things the way you want to be treated.',
 'O · Own My Actions': 'O is for Own My Actions. Take responsibility for what you do, good or bad.',
 'N · Never Give Up': 'N is for Never Give Up. Keep trying, even when it is hard.',
 'G · Grow Every Day': 'G is for Grow Every Day. Learn something new and get a little better each day.',
 'Media Center': 'Our library, full of books you can read and borrow, plus computers.',
 'Cafeteria': 'Where we eat lunch together.',
 'Gym': 'The big room for PE, games and assemblies.',
 'Office': 'Where visitors sign in and the office staff help everyone.',
 'Health Room': 'Where you go if you feel sick or get hurt.',
 'Car Rider Hallway': 'The hallway where car riders wait to be picked up.',
 'Art': 'The special where you draw, paint and build things.',
 'Music': 'The special where you sing, play instruments and learn about sound.',
 'PE': 'Physical education. The special where you move, play games and get strong.',
 'Recess': 'Free time to play outside.',
 'Blacktop': 'The paved area outside for games like four square and basketball.',
 'Playground': 'The place outside with swings, slides and space to run.',
 'Morning Announcements': 'The news everyone hears at the start of the school day.',
 'Bus Ride': 'The trip to and from school on the school bus.',
 'Lunch': 'The time in the middle of the day when we eat.',
 'Line Leader': 'The student at the front of the line who leads the class.',
 'Homework': 'Practice work you take home and do after school.',
 'Dismissal': 'The end of the school day, when everyone heads home.',
 'Field Day': 'A day of outdoor games and races with your class.',
 'Book Fair': 'When the school sells books for a few days. Time to pick a new favorite!',
 'Winter Concert': 'A show where students sing and play music for families in winter.',
 'Spirit Week': 'A week of fun dress-up days to show school spirit.',
 'Picture Day': 'The day everyone gets a school photo taken. Smile!',
 'Science Fair': 'Students show off science projects they made.',
 'Reading': 'Looking at words and understanding the story or facts.',
 'Math': 'Working with numbers, shapes and patterns.',
 'Science': 'Asking questions about the world and testing ideas to find answers.',
 'Spelling': 'Putting letters in the right order to make words.',
 'Writing': 'Putting your ideas into words on paper.',
 'Social Studies': 'Learning about people, places, maps and history.',
}
ROSTER = [('Ace', 'Line leader', 'kid-ace'), ('Sunny', 'Book worm', 'kid-sunny'), ('Rocket', 'Fast runner', 'kid-rocket'),
          ('Star', 'Class artist', 'kid-star'), ('Scout', 'Science whiz', 'kid-scout'), ('Pixel', 'Math champ', 'kid-pixel')]
TAGLINE = ('Play your cards.', 'Lead the herd.')
HOWTO = 'You vs. 3 classmates · 6 categories a game · lowest score wins'
NOTE = 'Made for the Darnestown Elementary PTA. Not an MCPS product. MCPS does not endorse this product. Prototype 1.10, not for sale.'
HERO_ALT = 'Darnestown ES Mustangs seal with Mustang Strong'

def js(v):
    import json
    return json.dumps(v, ensure_ascii=False)

def sub1(s, old, new, label):
    n = s.count(old)
    if n != 1:
        raise SystemExit(f'kidify: expected 1 match for {label}, found {n}')
    return s.replace(old, new)

def block(s, start, end_marker, new, label):
    a = s.find(start)
    if a < 0:
        raise SystemExit(f'kidify: missing {label}')
    b = s.find(end_marker, a)
    if b < 0:
        raise SystemExit(f'kidify: no end for {label}')
    return s[:a] + new + s[b + len(end_marker):]

def kidify(s):
    # ---- page shell
    s = sub1(s, '<meta name="apple-mobile-web-app-title" content="Homecoming">', '<meta name="apple-mobile-web-app-title" content="Go Mustangs">', 'home screen title')
    s = sub1(s, '<link rel="apple-touch-icon" href="icon-180.png">', '<link rel="apple-touch-icon" href="darnestown/icon-180.png">', 'touch icon')
    s = sub1(s, '<link rel="icon" href="icon-192.png">', '<link rel="icon" href="darnestown/icon-192.png">', 'icon')
    s = sub1(s, '<link rel="manifest" href="manifest.webmanifest">', '<link rel="manifest" href="darnestown/manifest.webmanifest">', 'manifest')
    s = re.sub(r'/\* VOICE:[^*]*\*/', '/* Darnestown school spirit deck */', s, count=1)
    s = sub1(s, 'Bands<i>|</i>Classics<i>|</i>Mascots<i>|</i>Grads<br>The Divine Nine', 'Pride<i>|</i>Strong<i>|</i>Our School<br>Specials<i>|</i>Events<i>|</i>Learning', 'category tabs')
    s = sub1(s, '<h1 class="wtitle wm"><span>HBCU</span><span>HOMECOMING</span></h1>', '<h1 class="wtitle wm"><span>GO</span><span>MUSTANGS!</span></h1>', 'heading')
    s = sub1(s, '<div class="wsub wm">The Card Game</div>', '<div class="wsub wm">The Darnestown Card Game</div>', 'subhead')
    s = sub1(s, '<img src="art/hero2.jpg" alt="Marching band trumpet player">', f'<img src="art/ms_poster.jpg" alt="{HERO_ALT}">', 'hero')
    s = sub1(s, '<span>Play your cards</span><span>to run the Yard.</span>', f'<span>{TAGLINE[0]}</span><span>{TAGLINE[1]}</span>', 'tagline')
    s = sub1(s, '<p>You vs. 3 players from campus · 6 categories a game · lowest score wins</p>', f'<p>{HOWTO}</p><p class="nonendorse">{NOTE}</p>', 'how to play line')
    s = sub1(s, '<div class="ihc wm"><span>HBCU</span><span>HOMECOMING</span></div>', '<div class="ihc wm"><span>GO</span><span>MUSTANGS!</span></div>', 'intro heading')
    s = sub1(s, '<img class="iimg" id="iimg" src="art/hero2.jpg" alt="">', f'<img class="iimg" id="iimg" src="art/ms_poster.jpg" alt="{HERO_ALT}">', 'intro image')
    s = sub1(s, '<button class="iskip" id="iskip" type="button">Skip</button>', '<button class="iskip" id="iskip" type="button" aria-label="Skip the intro">Skip</button>', 'skip button')
    s = s.replace('// 1. stripes sweep + HBCU HOMECOMING', '// 1. stripes sweep + title')

    # ---- deck data: only the school deck ships
    cats_js = 'const CATS=[\n' + ',\n'.join(f'[{js(c)},{js(items)}]' for c, items in CATS) + '];\n'
    s = block(s, 'const CATS=[', ']];\n', cats_js, 'default CATS')
    for name in ['KAPPA_CATS', 'HOWARD_CATS', 'TUSKEGEE_CATS', 'GAMECOCK_CATS', 'LAW_CATS', 'MUSTANG_CATS', 'LINCOLN_CATS', 'NEWBURGH_CATS']:
        s = block(s, f'const {name}=[', ']];\n', '', name)
    s = re.sub(r"\n(?:KAPPA|HOWARD|GAMECOCK|LAW|MUSTANG)_CATS\.push\(.*?\]\]\);", '', s, flags=re.S)
    s = re.sub(r"if\(EDITION==='\w+'\)CATS\.splice\(0,CATS\.length,\.\.\.\w+\);\n", '', s)
    s = block(s, 'const STUDY={', '};\n', 'const STUDY={};\n', 'STUDY')
    s = block(s, '/*NBROSTER*/', '/*END NBROSTER*/\n', '', 'NBROSTER')
    s = block(s, 'STUDY.newburgh={', '};\n', '', 'STUDY.newburgh')
    s = block(s, 'STUDY.lincoln={', '};\n', '', 'STUDY.lincoln')
    s = block(s, 'STUDY.mustangs={', '};\n', 'STUDY.mustangs=' + js({k: [v, ''] for k, v in DEFS.items()}) + ';\n', 'STUDY.mustangs')
    s = block(s, 'const ROSTER=[', "['Ms. Valerie','Front office','valerie'],['Coach Evan','Recess coach','evan'],['Mr. Micah','Science club','micah'],['Ms. Marisol','Field trip guide','marisol']);\n",
              'const ROSTER=' + js([list(r) for r in ROSTER]) + ';\n', 'ROSTER')
    s = block(s, 'const SHORT={', '};\n', 'const SHORT=' + js(SHORT) + ';\n', 'SHORT')
    s = block(s, 'const CLASH=[', '];\n', 'const CLASH=[];\n', 'CLASH')

    # ---- action cards keep their kid names everywhere (internal keys too)
    s = s.replace("'Clear the Yard'", "'Clean Up'").replace("'Homecoming'", "'Giddy Up'")
    s = block(s, 'const KN=k=>', '||k;\n', "const KN=k=>({'Stroll Back':'Turn Around','Called Out':'Time Out'}[k])||k;\n", 'KN')
    s = block(s, 'const WINV=', ';\n', "const WINV=['crossed','the finish line'];\n", 'WINV')
    s = block(s, 'const SMALL=', ';\n', 'const SMALL=false;\n', 'SMALL')
    s = block(s, 'const TALK={', '};\nif(EDITION===\'mustangs\')Object.assign(TALK,{', 'const TALK={home:[],wrong:[],last:[],rollcall:[],', 'TALK')
    s = s.replace('wrong:["Oops!","Try again!","Check Study Hall!"]', 'wrong:["Oops!","Try again!","Check the Dictionary!"]')
    s = s.replace('});\nlet talkUntil=0;', '};\nlet talkUntil=0;', 1)

    # ---- names and links
    s = block(s, 'const EDNAME=', ';\n', "const EDNAME='GO MUSTANGS';\n", 'EDNAME')
    s = block(s, 'const EDURL=', ';\n', "const EDURL=location.origin+location.pathname+'#daily';\n", 'EDURL')
    s = re.sub(r"'yard\|'", "'ms|'", s)
    s = re.sub(r"'yard(?=[A-Z])", "'ms", s)

    # ---- the walkthrough: school cards only
    s = re.sub(r"(?:LN|NB)\?'(?:[^'\\]|\\.)*':", '', s)
    tern = r"M\?('(?:[^'\\]|\\.)*')(?::(?:K|H|T|GC|L)\?'(?:[^'\\]|\\.)*')*:'(?:[^'\\]|\\.)*'"
    s = re.sub(tern, r'\1', s)
    for old, new in [("'Mustangs'", "'Mascot'"), ("'Pumpkin Palooza'", "'Field Day'"), ("face:'Library'", "face:'Media Center'"), ("face:'Recess'", "face:'Bus Ride'"),
                     ("'part of the School Day'", "'part of the School Day'")]:
        s = s.replace(old, new)

    s = re.sub(r"\$\{(?:NB\|\|)?LN\|\|K\|\|H\|\|T\|\|M\?'Each tile.*?only matches Sigma\.'\}", 'Each tile is its own category, so a Big Events card only matches Big Events.', s, count=1, flags=re.S)
    s = s.replace('Know the culture, get more moves.', 'Know your school, get more moves.')

    # ---- no Lincoln styles or walkthrough cards in the school deck
    s = re.sub(r"\n(?:@media\(max-height:700px\)\{)?body\.(?:lincoln|newburgh)[^\n]*", '', s)
    s = s.replace("const NB=EDITION==='newburgh',LN=", 'const LN=')
    s = s.replace("const LN=EDITION==='lincoln',", 'const ')
    # ---- the start screen setup that used to run in the browser
    a = s.find("if(EDITION==='newburgh'){document.body.classList.add('newburgh');")
    b = s.find("bar.appendChild(pt);}}}", a)
    if a < 0 or b < 0:
        raise SystemExit('kidify: missing newburgh start block')
    s = s[:a] + s[b + len("bar.appendChild(pt);}}}"):]
    a = s.find("if(EDITION==='lincoln'){document.body.classList.add('lincoln');")
    b = s.find("bar.appendChild(pt);}}}", a)
    if a < 0 or b < 0:
        raise SystemExit('kidify: missing lincoln start block')
    s = s[:a] + s[b + len("bar.appendChild(pt);}}}"):]
    a = s.find("if(EDITION==='mustangs'){document.body.classList.add('mustangs');")
    if a < 0:
        raise SystemExit('kidify: missing mustangs start block')
    b = s.find("bar.appendChild(ne);}}}", a)
    if b < 0:
        raise SystemExit('kidify: missing end of mustangs start block')
    stripes = "document.querySelectorAll('.wstripe rect,.istripe rect').forEach(r=>{const f=(r.getAttribute('fill')||'').toUpperCase();if(f==='#F4B223')r.setAttribute('fill','#F2B705');else if(f==='#D85D49')r.setAttribute('fill','#FBF7EE');});"
    s = s[:a] + "if(EDITION==='mustangs'){document.body.classList.add('mustangs');" + stripes + "}" + s[b + len("bar.appendChild(ne);}}}"):]

    # ---- Dictionary: plain definitions
    old = "`<span class=\"dw\">${esc(it)}</span>`).join('')}</div>`).join('');"
    new = "`<div class=\"dd\"><b>${esc(it)}</b> ${esc((STUDY.mustangs[it]||[''])[0])}</div>`).join('')}</div>`).join('');"
    s = sub1(s, old, new, 'dictionary rows')
    s = sub1(s, "<p>Every card and the category it belongs to. Study up before you play. It won't show during a game.</p>",
             "<p>Every card, its category and what it means. Read up before you play.</p>", 'dictionary intro')
    # ---- Blanche, Dec 17: all Mustang Strong cards share one color (blue)
    s = sub1(s, 'const color=ORDER[i++%4];', "const color=cat==='Mustang Strong'?(i++,'B'):ORDER[i++%4];", 'STRONG color')
    # ---- Blanche, Dec 17: How to play stands out on the start screen; the tutorial opens by itself on the first visit
    s = sub1(s, 'function afterIntro(){dailyLbl();', "function afterIntro(){dailyLbl();if(!tourDone()&&location.hash!=='#daily')setTimeout(()=>{if(!tourDone()&&!$('start').classList.contains('hide'))showGuide();},500);", 'auto tutorial')
    s = sub1(s, '<button class="btn alt" id="howBtn" type="button">How to play</button>', '<button class="btn alt" id="howBtn" type="button">How to play <span class="hs">Start here</span></button>', 'how button')
    # ---- plain words for young readers: "take" instead of "draw", no "opponent" or "discard"
    for old, new in [
        ('aria-label="Draw a card"', 'aria-label="Take a card"'),
        ('Next player draws 2 unless they stack.', 'Next player takes 2 cards unless they stack.'),
        ('Discard every card in your hand from this category.', 'Put down every card in your hand from this category.'),
        ('Every opponent draws 1.', 'Every other player takes 1 card.'),
        ('Next player draws 4 unless they stack.', 'Next player takes 4 cards unless they stack.'),
        ('Reverse play. A draw stack aimed at you goes back to whoever started it.', 'Turn play around. A +2 or +4 pile aimed at you goes back to whoever started it.'),
        ('`Draw ${S.stack.n} passed on. Direction reversed`', '`+${S.stack.n} sent back. Play turns around`'),
        (":'Direction reversed';splash('⤺'", ":'Play turns around';splash('⤺'"),
        ('Pick one opponent. They draw 2 and sit out their next turn.', 'Pick one player. They take 2 cards and miss their next turn.'),
        ('you must draw', 'you must take'),
        ('stack or draw', 'stack or take'),
        ('stacked. Draw ${S.stack.n}', 'stacked. Take ${S.stack.n}'),
        ('Next player draws 2 or stacks', 'Next player takes 2 or stacks'),
        ('Next player draws 4 or stacks', 'Next player takes 4 or stacks'),
        ('Everyone else draws 1', 'Everyone else takes 1'),
        ('Everyone but ${who} draws 1', 'Everyone but ${who} takes 1'),
        ('`Draw ${S.stack.n} passed on`', '`+${S.stack.n} passed on`'),
        ("'You draw 2':NAMES[target]+' draws 2'", "'You take 2':NAMES[target]+' takes 2'"),
        ("Draw 1.`", "Take 1.`"),
        ('Play a card or draw.', 'Play a card or take one.'),
        ('You draw 1 automatically', 'You take 1 automatically'),
        ('play the drawn card if it matches', 'play the new card if it matches'),
        ('you pick who draws 2', 'you pick who takes 2'),
        ('same draws', 'same cards'),
        ('costs you a draw', 'costs you a card'),
        ('Tap the deck to draw a card.', 'Tap the deck to take a card.'),
        ("'Draw, stack, win'", "'Take, stack, win'"),
        ('Tap the deck to draw.', 'Tap the deck to take a card.'),
        ('<span class="dlabel">DRAW</span>', '<span class="dlabel">TAKE</span>'),
        ('can go on a draw stack.', 'can go on a +2 or +4 pile.'),
        ('<p>Who draws 2?</p>', '<p>Who takes 2?</p>'),
        ('<h2>Called Out</h2>', '<h2>Time Out</h2>'),
        ("'Called out: '", "'Time out: '"),
        ('Skip all three opponents.', 'Skip all three other players.'),
        ("show up as an opponent.", "show up as a player you play against."),
    ]:
        if old not in s:
            raise SystemExit(f'kidify: plain-words anchor missing: {old}')
        s = s.replace(old, new)
    s = s.replace('</style>', '.dd{font:400 15px/1.4 Inter,sans-serif;color:#202124;margin:6px 0}\nbody.mustangs .srow:has(#howBtn){flex-wrap:wrap}body.mustangs #howBtn{flex:1 1 100%;order:-1;min-height:58px;font-size:25px;background:#FBF7EE!important;color:#14264A!important;border:3px solid #F2B705!important;display:flex;align-items:center;justify-content:center;gap:10px}body.mustangs #howBtn .hs{font:800 13px/1 Inter,sans-serif;font-style:normal;background:#F2B705;color:#14264A;border-radius:999px;padding:5px 9px;text-transform:uppercase;letter-spacing:.04em}.dd b{display:block;font-weight:700}\nbody::after{content:"PROTOTYPE · NOT FOR SALE";position:fixed;bottom:calc(env(safe-area-inset-bottom) + 3px);left:50%;transform:translateX(-50%);z-index:99999;pointer-events:none;font:700 9px/1 Inter,sans-serif;letter-spacing:.12em;color:#14264A;background:rgba(242,183,5,.8);padding:2px 7px;border-radius:999px;white-space:nowrap}\nbody.mustangs .handwrap{padding-bottom:calc(18px + env(safe-area-inset-bottom))!important}\n</style>', 1)
    return s

BANNED = re.compile(r'hbcu|homecoming|yard|divine|campus|grad|greek|frat|soror|band', re.I)
# Allowed leftovers: the repo address in the preview-card links, and the CSS word "gradient".
ALLOW = re.compile(r'github\.io/HBCU-Homecoming/|gradient', re.I)

def leftovers(s):
    out = []
    for i, line in enumerate(s.split('\n'), 1):
        clean = ALLOW.sub('', line)
        for m in BANNED.finditer(clean):
            out.append((i, m.group(0), clean[max(0, m.start() - 40):m.end() + 40]))
    return out
