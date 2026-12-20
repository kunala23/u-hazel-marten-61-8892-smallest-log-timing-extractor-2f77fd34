import os,subprocess,sys
os.makedirs('/input',exist_ok=True);os.makedirs('/output',exist_ok=True)
for f in os.listdir('/input'):os.remove('/input/'+f)
open('/input/t.in','w').write('took=007ms mytook=25ms took=12s Took=9ms took=1.5ms\ntook=123456789012345678901234567890ms')
subprocess.run([sys.executable,'main.py'],check=True)
assert open('/output/t.out').read()=='123456789012345678901234567922'
print('ok')
