import json,os,re
M=dict(happy='yay',sad='hug',tired='nap',anxious='safe',angry='vent',excited='hype',lonely='alone',bored='game')
W=re.compile(r'\w+').findall
N=lambda s:[w for w in W(s)if w[0].isupper()]
A=os.getenv('MAKEFUN_INPUT_DIR')or'/input'
B=os.getenv('MAKEFUN_OUTPUT_DIR')or'/output'
os.makedirs(B,exist_ok=1)
for f in os.listdir(A):
 c=json.load(open(A+'/'+f));h=c['history'];m=c['message'];g={w.lower()for w in W(m)if len(w)>2};r=[]
 for t in[l[6:]for l in h if l[:6]=='user: ']:
  if any(w.lower()in g and len(w)>2 for w in W(t)):r+=[n for n in N(t)if n not in r]
 open(B+'/'+f[:-3]+'.out','w').write(json.dumps({'reply':f"{c['name']}, {M[c['mood']]}! I recall {', '.join(r)or'you'}.",'remember':N(m)}))
