import os
from bisect import bisect_left
def main():
    f='/input/'+os.listdir('/input')[0]
    data=open(f).read().split()
    T=int(data[0]); i=1; out=[]
    for _ in range(T):
        N=int(data[i]); i+=1
        tails=[]
        for k in range(N):
            x=int(data[i+k])
            j=bisect_left(tails,x)
            if j==len(tails): tails.append(x)
            else: tails[j]=x
        i+=N
        out.append(str(len(tails)))
    open('/output/'+os.listdir('/input')[0].replace('.in','.out'),'w').write('\n'.join(out)+'\n')
main()
