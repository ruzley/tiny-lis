import glob,bisect
f=glob.glob('/input/*.in')[0]
d=map(int,open(f).read().split());e=d.__next__
w=open('/output/'+f[7:-3]+'.out','w').write
for _ in ' '*e():
 p=[]
 for _ in ' '*e():i=bisect.bisect_left(p,x:=e());p[i:i+1]=x,
 w(f'{len(p)}\n')
