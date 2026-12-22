import os,re
from glob import glob
i=os.getenv('MAKEFUN_INPUT_DIR','/input')
o=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
f=glob(i+'/*.in')[0]
s=sum(map(int,re.findall(rb'took=(\d{1,30})ms',open(f,'rb').read())))
os.makedirs(o,exist_ok=True)
for x in glob(o+'/*'):
 if os.path.isfile(x):os.remove(x)
p=o+'/'+os.path.basename(f)[:-3]+'.out'
open(p,'w').write(str(s)+'\n')
os.chmod(p,0o644)
