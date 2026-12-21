import os, re
print(sum(map(int, re.findall(r'took=(\d{1,30})ms', open(a:='/input/'+os.listdir('/input')[0]).read()))), file = open('/output'+a[6: -2]+'out','w'))