from bisect import*;import glob
f=glob.glob('/input/*')[0]
a=map(int,open(f).read().split());next(a);w=open(f'/output/{f[7:-3]}.out','w').write
for n in a:
 t=[]
 for x in[next(a)for _ in[0]*n]:j=bisect_left(t,x);t[j:j+1]=[x]
 w(f'{len(t)}\n')