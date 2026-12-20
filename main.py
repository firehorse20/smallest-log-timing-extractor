import os
import re
open(os.environ.get('MAKEFUN_OUTPUT_DIR','/output')+'/'+(y:=os.listdir(x:=os.environ.get('MAKEFUN_INPUT_DIR','/input'))[0])[:-2]+'out','w').write(str(sum(map(int,re.findall(r'took=(\d{1,30})ms',open(x+'/'+y).read())))))