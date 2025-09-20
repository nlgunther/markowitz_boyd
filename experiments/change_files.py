import re, os
dr = r'C:\Users\nlgun\personal\nlgcode\optimize_markowitz\markowitz-reference'

def testfile(s:str):
    return os.path.splitext(s)[1] == '.log' and not s.startswith('~$')
    
testedpaths = [path := os.path.join(dr,fn) for fn in os.listdir(dr) if testfile(fn)]
print([os.path.basename(path) for path in testedpaths])

for path in testedpaths:
    os.rename(path, re.sub(r'\.log$', '_082825.log', path))
