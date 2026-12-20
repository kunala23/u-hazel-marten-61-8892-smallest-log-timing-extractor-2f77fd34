from glob import*;from re import*
f=glob('/input/*')[0]
open('/output/'+f[7:-2]+'out','w').write(str(sum(map(int,findall('took=(\d+)ms',open(f).read())))))