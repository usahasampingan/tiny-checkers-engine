import json,os,sys,urllib.request
F=[];R=[]
for i in range(32):
 r=i//4;R+=[r];F+=[i%4*2+r%2]
def Q(f,r):return r*4+(f-r%2)//2 if 0<=f<8 and 0<=r<8 and (f+r)%2==0 else -1
A=[[] for _ in range(32)];B=[[] for _ in range(32)];C=[[] for _ in range(32)]
D=[[] for _ in range(32)];E=[[] for _ in range(32)];G=[[] for _ in range(32)]
for i in range(32):
 f,r=F[i],R[i]
 for a,b in ((-1,-1),(1,-1),(-1,1),(1,1)):
  d=Q(f+a,r+b)
  if d>=0:C[i]+=[d];(A if b>0 else B)[i]+=[d]
  o=Q(f+a,r+b);l=Q(f+2*a,r+2*b)
  if o>=0 and l>=0:G[i]+=[(o,l)];(D if b>0 else E)[i]+=[(o,l)]
M=[100+8*R[i]+(12 if R[i]==0 else 0) for i in range(32)]
K=[300+14-abs(2*F[i]-7)-abs(2*R[i]-7) for i in range(32)]
I=10**9;N=0;T={};U=40000
class O(Exception):pass
def J(b,c,p,s,h,t,o):
 w=D[c] if p==1 else E[c] if p==-1 else G[c];y=0
 for v,l in w:
  if b[v]*s<0 and not b[l]:
   y=1;z=b[v];b[v]=0;b[c]=0;b[l]=p;d=7 if s>0 else 0
   if abs(p)==1 and R[l]==d:o+=[(tuple(h+[l]),tuple(t+[v]))]
   else:J(b,l,p,s,h+[l],t+[v],o)
   b[v]=z;b[c]=p;b[l]=0
 if not y and len(h)>1:o+=[(tuple(h),tuple(t))]
def P(b,s):
 l=list(b);o=[]
 for i,p in enumerate(l):
  if p*s>0:J(l,i,p,s,[i],[],o)
 return o
def g(b,s):
 o=P(b,s)
 if o:return o
 l=list(b);m=[]
 for i,p in enumerate(l):
  if p*s>0:
   w=A[i] if p==1 else B[i] if p==-1 else C[i]
   for d in w:
    if not l[d]:m+=[((i,d),())]
 return m
def a(b,m,s):
 n=list(b);h,t=m;p=n[h[0]];n[h[0]]=0
 for x in t:n[x]=0
 d=7 if s>0 else 0
 n[h[-1]]=p if abs(p)==2 or R[h[-1]]!=d else 2*s
 return tuple(n)
def e(b,s):
 v=0
 for i,p in enumerate(b):
  if p:
   k=i if p>0 else 31-i
   v+=(M[k] if abs(p)==1 else K[k])*(1 if p>0 else -1)
 return v*s
def Z(b,s,x,y,p):
 global N;N+=1
 if N>U:raise O
 t=e(b,s)
 if t>=y:return y
 if t>x:x=t
 if p>24:return x
 for m in P(b,s):
  v=-Z(a(b,m,s),-s,-y,-x,p+1)
  if v>=y:return y
  if v>x:x=v
 return x
def S(b,s,d,x,y,p):
 global N;N+=1
 if N>U:raise O
 k=(b,s);n=T.get(k);o=x;w=y
 if n and n[0]>=d:
  _,v,f,_=n
  if f==2:return v
  if f==1 and v>x:x=v
  elif f==0 and v<y:y=v
  if x>=y:return v
 m=g(b,s)
 if not m:return -100000+p
 if d==0:return Z(b,s,x,y,p)
 if n:
  q=n[3]
  if q in m:m.remove(q);m.insert(0,q)
 m.sort(key=lambda m:-len(m[1]))
 t=-I;u=m[0]
 for v in m:
  r=-S(a(b,v,s),-s,d-1,-y,-x,p+1)
  if r>t:t=r;u=v
  if t>x:x=t
  if x>=y:break
 T[k]=(d,t,0 if t<=o else 1 if t>=w else 2,u)
 return t
def H(b,s):
 global N
 m=g(b,s)
 if len(m)==1:return m[0]
 N=0;t=m[0];r={v:0 for v in m}
 try:
  for d in range(1,13):
   m.sort(key=lambda v:-r[v])
   x=-I;c=t
   for v in m:
    q=-S(a(b,v,s),-s,d-1,-I,-x,1)
    r[v]=q
    if q>x:x=q;c=v
   t=c
 except O:pass
 return t
V="abcdefgh"
def W(i):return V[F[i]]+str(R[i]+1)
def X(m):return "".join(W(i) for i in m[0])
def Y(z):
 z=z.split();d={".":0,"b":1,"B":2,"w":-1,"W":-2}
 return tuple(d[c] for c in z[0]),1 if z[1]=="b" else -1
L=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("MAKEFUN_ENV_URL is not set")
def D2(p,q):
 r=urllib.request.Request(L+p,data=json.dumps(q).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(r) as s:return json.load(s)
 except urllib.error.HTTPError as e:sys.exit(f"{p}: HTTP {e.code} {e.read().decode(errors='replace')}")
if __name__=="__main__":
 while True:
  G2=D2("/game",{})
  if G2["status"]=="done":break
  while G2["status"]=="your_move":
   b,s=Y(G2["position"]);v=X(H(b,s))
   if v not in G2["legal_moves"]:v=G2["legal_moves"][0]
   G2=D2("/move",{"game":G2["game"],"move":v})
  print(f"game {G2['game']}: {G2['outcome']} by {G2['reason']}",file=sys.stderr)
 print(f"done: {G2.get('wins')} won, {G2.get('draws')} drawn, {G2.get('losses')} lost",file=sys.stderr)
