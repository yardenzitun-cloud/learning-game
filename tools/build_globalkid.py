#!/usr/bin/env python3
"""Build the Global Kid demo (globalkid/index.html) from the main app.

The demo is a branded copy of index.html for a meeting with a learning-center owner:
- its own localStorage key, so it never touches the family's progress on the same site
- voice bundles are shared with the main app (loaded from the parent folder)
- two ready-made demo profiles: kindergarten (track tohar) and grade 1 (track yonatan)
- only generic subjects (colors/shapes, numbers, feelings, reading, math); no weekly Torah quiz, no service worker

Run from the repo root after changing index.html:  python3 tools/build_globalkid.py
"""
import os, re

SRC = 'index.html'
OUT = 'globalkid/index.html'
s = open(SRC, encoding='utf-8').read()


def rep(old, new, cnt=1):
    global s
    n = s.count(old)
    assert n == cnt, (old[:70], n)
    s = s.replace(old, new)


rep('<title>הרפתקת הלמידה</title>', '<title>גלובלקיד · למידה בכיף</title>')
rep('<link rel="manifest" href="manifest.json">', '')
rep('<script>if("serviceWorker" in navigator&&location.protocol==="https:")navigator.serviceWorker.register("sw.js").catch(()=>{});</script>', '')
rep("const KEY='kidsLearnApp.v3';", "const KEY='globalkidDemo.v1';")
rep("e.src='voice_extra.js", "e.src='../voice_extra.js")
rep("sc.src='voice_'+k", "sc.src='../voice_'+k")
rep('<div class="title">🌟 הרפתקת הלמידה</div>',
    '<div class="title">🌍 גלובלקיד <span style="font-size:.62em;opacity:.75">· מוכנים לכיתה א׳</span></div>')
# demo profiles on first open
rep("if(!S)S={pin:'1234',unlockAll:false,kids:{}};",
    "if(!S)S={pin:'1234',unlockAll:false,kids:{},profiles:[{id:'d1',name:'נועה',gender:'f',track:'tohar',char:'bunny'},{id:'d2',name:'איתי',gender:'m',track:'yonatan',char:'fox'}]};")
# demo-only tweaks, applied after everything else is defined
tweak = """<script>
TRACKS.tohar.grade='גן חובה';TRACKS.tohar.subjects=['gan1','gan2','emo1'];
TRACKS.yonatan.grade='כיתה א׳';TRACKS.yonatan.subjects=['heb1','math1','emo1'];
weekly=()=>null;
SUBJECTS.heb1.book='אותיות וניקוד';SUBJECTS.math1.book='חשבון כיתה א׳';
try{buildKids();home();}catch(e){}
</script>
</body>"""
i = s.rindex('</body>')
s = s[:i] + tweak + s[i + len('</body>'):]

os.makedirs('globalkid', exist_ok=True)
open(OUT, 'w', encoding='utf-8').write(s)
print('wrote', OUT, len(s))
