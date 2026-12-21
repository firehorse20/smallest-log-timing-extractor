import re
import glob
print(sum(map(int, re.findall(r'took=(\d{1,30})ms', open(a:=glob.glob('/input/*')[0]).read()))), file=open('/output'+a[6:-2]+'out','w'))