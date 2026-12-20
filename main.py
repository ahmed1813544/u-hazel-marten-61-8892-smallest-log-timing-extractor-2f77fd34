import os,re
g=os.getenv
i=g('MAKEFUN_INPUT_DIR','/input');o=g('MAKEFUN_OUTPUT_DIR','/output')
n=os.listdir(i)[0]
open(o+'/'+n[:-2]+'out','w').write(str(sum(map(int,re.findall(r'took=(\d+)ms',open(i+'/'+n).read())))))
