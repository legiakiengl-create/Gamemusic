import re,os,json
s=open('src/index.html').read()
V='U+0102-0103,U+0110-0111,U+0128-0129,U+0168-0169,U+01A0-01A1,U+01AF-01B0,U+0300-0301,U+0303-0304,U+0308-0309,U+0323,U+0329,U+1EA0-1EF9,U+20AB'
LE='U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF'
LA='U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD'
css=''
for fam,slug,ws in [('Baloo 2','baloo-2',[700,800]),('Be Vietnam Pro','be-vietnam-pro',[400,500,700])]:
  for w in ws:
    for sub,rng in [('vietnamese',V),('latin-ext',LE),('latin',LA)]:
      css+=f'@font-face{{font-family:"{fam}";font-style:normal;font-weight:{w};font-display:swap;src:url(fonts/{slug}-{sub}-{w}-normal.woff2) format("woff2");unicode-range:{rng}}}\n'
s=s.replace('/*FONTS*/',css)
icon=open('icon.svg').read().replace('width="1024" height="1024"','').strip()
os.makedirs('www/js',exist_ok=True)
for f in os.listdir('www/js'):os.remove('www/js/'+f)
for f in sorted(os.listdir('src/js')):
  t=open('src/js/'+f).read().replace('/*GLY*/',open('gly.js').read()).replace('/*ICON*/',icon)
  open('www/js/'+f,'w').write(t)
open('www/index.html','w').write(s)
files=['./','index.html','manifest.json']+['js/'+f for f in sorted(os.listdir('www/js'))]+['fonts/'+f for f in sorted(os.listdir('www/fonts'))]+['icons/'+f for f in sorted(os.listdir('www/icons'))]
for d in ['piano','guitar','perc']: files+=[f's/{d}/{f}' for f in sorted(os.listdir('www/s/'+d))]
open('www/sw.js','w').write("const C='musicpg-v9';const F="+json.dumps(files)+""";
self.addEventListener('install',e=>{e.waitUntil(caches.open(C).then(c=>c.addAll(F)).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==C).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{if(e.request.method!=='GET')return;e.respondWith(caches.match(e.request,{ignoreSearch:true}).then(r=>r||fetch(e.request).then(res=>{const cp=res.clone();caches.open(C).then(c=>c.put(e.request,cp));return res})))});
""")
print('ok',len(s))
