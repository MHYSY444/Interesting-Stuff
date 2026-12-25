import re,os,glob
R='../code/'
import os; os.makedirs('snip',exist_ok=True)
for f in glob.glob(R+'src/*.[ch]')+glob.glob(R+'frodo/*.[ch]')+glob.glob(R+'x86/*.[cS]')+glob.glob(R+'arm/*.[cS]')+glob.glob(R+'test/*.c')+glob.glob(R+'tools/*.py'):
    cur=None;buf=[]
    for l in open(f):
        m=re.match(r'\s*(?:/\*|#)\[(\w+)\](?:\*/)?\s*$',l)
        if m:
            if m.group(1)=='end':
                while buf and not buf[-1].strip(): buf.pop()
                ind=min((len(x)-len(x.lstrip()) for x in buf if x.strip() and not x.startswith('.') and not x.startswith('SYM')),default=0)
                if any(x.strip() and not x.startswith(' ') for x in buf): ind=0
                n=os.path.relpath(f,R).replace('/','-').replace('.','-')+'-'+cur+'.txt'
                open('snip/'+n,'w').write(''.join(x[ind:] if x.strip() else x for x in buf)); cur=None
            else: cur=m.group(1);buf=[]
        elif cur: buf.append(l.rstrip()+'\n')
