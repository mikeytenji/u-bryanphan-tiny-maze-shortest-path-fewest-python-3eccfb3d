from glob import*
f,=glob('/input/*')
t=open(f).read().split()[1:];a=''
while t:
 R,C=map(int,t[:2]);W=C+1;g='#'*W+'#'.join(t[2:2+R])+'#'*W;t=t[2+R:];e=g.index('E');d=0;F=v={g.index('S')}
 while F and e not in F:
  F={p+d for p in F for d in(1,-1,W,-W)if g[p+d]!='#'}-v;v|=F;d+=1
 a+=str(d*(e in F)or-1)+chr(10)
open('/output/'+f[7:-2]+'out','w').write(a)
