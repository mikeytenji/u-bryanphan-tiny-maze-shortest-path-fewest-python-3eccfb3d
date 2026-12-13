import os
f,=os.listdir('/input')
t=open('/input/'+f).read().split();i=1;a=''
while t[i:]:
 R,C=map(int,t[i:i+2]);W=C+1;g='#'*W+'#'.join(t[i+2:i+2+R])+'#'*W;i+=2+R;s=g.index('S');e=g.index('E');d=0;F=v={s}
 while F and e not in F:
  F={n for p in F for n in(p+1,p-1,p+W,p-W)if g[n]!='#'}-v;v|=F;d+=1
 a+=str(d if e in F else-1)+chr(10)
open('/output/'+f[:-2]+'out','w').write(a)
