# SPDX-License-Identifier: MIT
import json,os,urllib.request
E=os.environ.get("MAKEFUN_ENV_URL")or exit(1)
M=100000;VM=[0]*32;VK=[0]*32;R=[1,1,-1,-1];F=[-1,1,-1,1];S=[[-1]*4 for _ in range(32)]
for q in range(32):
 r=q//4;f=(q%4)*2+r%2;m=[0,0,2,4,7,11,16,0][r]+3*(1<r<6 and 1<f<6)-(f%7==0)
 if r==0:m+=[0,0,8,0,4,0,8,0][f]
 VM[q]=100+m;VK[q]=130+3*(min(f,7-f)+min(r,7-r))-6
 for d in range(4):
  a,b=r+R[d],f+F[d]
  S[q][d]=a*4+b//2 if 0<=a<8 and 0<=b<8 else-1
J=[[S[S[q][d]][d]if S[q][d]>=0 else-1 for d in range(4)]for q in range(32)]
C=[0xF0000000,15];TT={};KI=[0]*128;ND=[0,0];HI=[0]*1024
def G(b,w,k,s):
 u=(b,w)[s];t=(w,b)[s];o=u|t;mv=[];cp=[];st=[];m=u
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l;g=(k>>q)&1;d=range(4)if g else range(2*s,2*s+2);j=False
  for x in d:
   z=J[q][x];e=S[q][x]
   if z>=0 and not(o>>z)&1 and(t>>e)&1:j=True;break
   if e>=0 and not(o>>e)&1:st.append(q|e<<5)
  if j:_j(q,q,g,d,o^l,t,0,s,mv,cp)
 return(mv,cp)if mv else(st,[0]*len(st))
def _j(a,q,g,d,o,t,n,s,mv,cp):
 y=False
 for x in d:
  z=J[q][x]
  if z<0 or(o>>z)&1:continue
  e=S[q][x]
  if not(t>>e)&1:continue
  y=True;v=n|1<<e
  if not g and(C[s]>>z)&1:
   h=a|z<<5|v<<10
   if h not in mv:mv.append(h);cp.append(v)
  else:_j(a,z,g,d,o^1<<e,t^1<<e,v,s,mv,cp)
 if not y and n:
  h=a|q<<5|n<<10
  if h not in mv:mv.append(h);cp.append(n)
def V(b,w,k,s):
 v=0;t=0;nb=0;nw=0;m=b
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l;z=(k>>q)&1;nb+=1;v+=VK[q]if z else VM[q];t+=130 if z else 100
 m=w
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l;z=(k>>q)&1;nw+=1;v-=VK[31-q]if z else VM[31-q];t-=130 if z else 100
 u=v+int(t*(24-nb-nw)/96)
 return(u,-u)[s]
def K(b,w,k,s,y,f,t,c):
 h=(k>>f)&1;a=1<<f;e=1<<t
 b,w=(b^a|e,w&~c)if s==0 else(b&~c,w^a|e)
 n=k&~c
 return b,w,(n^(a|e)if h else n|e if(C[s]>>t)&1 else n),0 if c else y+1
def X(b,w,k,s,y,d,a,be,p,g):
 ND[0]+=1
 if ND[0]>=20000:ND[1]=1;return 0
 if y>=40:return 0
 mv,cp=G(b,w,k,s);n=len(mv)
 if n==0:return-M+p
 if p>=128 or(d<=0 and not cp[0]):return V(b,w,k,s)
 if d<0:d=0
 e=TT.get((b,w,k,s,y));tm=e[3]if e else-1
 if e and e[0]>=d and(e[2]==1 or(e[2]==2 and e[1]>=be)or(e[2]==3 and e[1]<=a)):return e[1]
 o=sorted(range(n),key=lambda i:(mv[i]==tm,cp[i].bit_count(),mv[i]==KI[p],HI[mv[i]&1023]),reverse=True)
 be2=-M-1;bm=mv[o[0]];a0=a
 for i in o:
  h=mv[i];c=cp[i];f=h&31;t=(h>>5)&31;nb,nw,nk,nq=K(b,w,k,s,y,f,t,c);v=-X(nb,nw,nk,s^1,nq,d-1,-be,-a,p+1,g+1)
  if ND[1]:return 0
  if v>be2:be2=v;bm=h
  if v>a:a=v
  if a>=be:
   if c==0:KI[p]=h;HI[h&1023]+=d*d+1
   break
 if len(TT)<250000:TT[(b,w,k,s,y)]=(d,be2,3 if be2<=a0 else 2 if be2>=be else 1,bm)
 return be2
def Q(b,w,k,s,y,g):
 mv,cp=G(b,w,k,s);n=len(mv)
 if n==1:return mv[0]
 o=list(range(n));sc=[0]*n;be=mv[0];ND[0]=0
 for d in range(1,33):
  ND[1]=0;a=-M-1;ok=True
  for i in o:
   h=mv[i];c=cp[i];f=h&31;t=(h>>5)&31;nb,nw,nk,nq=K(b,w,k,s,y,f,t,c);v=-X(nb,nw,nk,s^1,nq,d-1,-M-1,-a,1,g+1)
   if ND[1]:ok=False;break
   sc[i]=v
   if v>a:a=v
  if not ok:break
  o.sort(key=lambda i:sc[i],reverse=True);be=mv[o[0]]
  if sc[o[0]]>=M-128:break
 return be
def P(t,y):
 with urllib.request.urlopen(E+t,json.dumps(y).encode())as r:return json.load(r)
def H(f,t,c,b,w,k,s):
 o=b|w;g=(k>>f)&1;d=range(4)if g else range(2*s,2*s+2)
 def r(q,n,z):
  if n==0:return[q]if q==t else None
  for x in d:
   e=J[q][x]
   if e<0 or(z>>e)&1:continue
   y=S[q][x]
   if not(n>>y)&1:continue
   if not g and(C[s]>>e)&1:
    if e==t and n==1<<y:return[q,e]
    continue
   u=r(e,n^1<<y,z^1<<y)
   if u:return[q]+u
  return None
 return[f,t]if c==0 else r(f,c,o^1<<f)or[f,t]
Z="a1c1e1g1b2d2f2h2a3c3e3g3b4d4f4h4a5c5e5g5b6d6f6h6a7c7e7g7b8d8f8h8"
while True:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  p,sd,y=g["position"].split();b=w=k=0
  for i,ch in enumerate(p):
   z="bBwW".find(ch)
   if z+1:
    if z<2:b|=1<<i
    else:w|=1<<i
    if z&1:k|=1<<i
  s=sd=="w";h=Q(b,w,k,s,int(y),g["plies"]);f=h&31;t=(h>>5)&31
  mv="".join(Z[2*q:2*q+2]for q in H(f,t,h>>10,b,w,k,s))
  if mv not in g["legal_moves"]:mv=g["legal_moves"][0]
  g=P("/move",{"game":g["game"],"move":mv})
