import json,os,re
W=re.compile(r'[^\W_]+').findall
S={'Hi','Hello','Hey','Oh','Yes','No','Please','Thanks','Thank','The','A','An','It','This','That','My','We','You','He','She','They','His','Her','Their','Our','Your','And','But','Or','So','If','When','What','How','Why','Where','Who','Good','Great','Nice','Wow','Ah','Ok','Okay'}
def N(s):return[w for w in W(s)if w[0].isupper()and w!='I'and w not in S]
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'woohoo','lonely':'company','bored':'game'}
F=sorted(f for f in os.listdir('/input')if f.endswith('.in'))
if not F:raise SystemExit('no .in file in /input')
i=F[0]
c=json.load(open('/input/'+i))
n,m,h,g=c['name'],c['mood'],c['history'],c['message']
w=[x.lower()for x in W(g)]
R=[]
for s in h:
 if s[:6]=='user: ':
  t=s[6:];u=[x.lower()for x in W(t)]
  if any(len(x)>2 and x in u for x in w):
   for y in N(t):
    if y not in R:R.append(y)
t=('i remember '+' '.join(R))if R else'tell me more.'
r=n+', '+M.get(m,'hello')+'! '+t
L=[s[11:]for s in h[::-1]if s[:11]=='companion: ']
if L and[w.lower()for w in W(r)]==[w.lower()for w in W(L[0])]:r+=' i am here.'
os.makedirs('/output',exist_ok=True)
open('/output/'+i[:-3]+'.out','w').write(json.dumps({'reply':r,'remember':list(dict.fromkeys(N(g)))})+'\n')
