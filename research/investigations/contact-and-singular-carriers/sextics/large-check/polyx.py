from large import *
import re,math,itertools
from rank43 import minor
from sympy.polys.matrices import DomainMatrix
def parse(st):
    out=R.zero
    variables={str(v):i for i,v in enumerate(R.gens)}
    for term in st.replace('-','+-').split('+'):
        if not term: continue
        c=QQ(-1 if term.startswith('-') else 1)
        powers=[0]*len(variables)
        for part in term.lstrip('-').split('*'):
            if part[0].isdigit():
                c*=QQ(*map(int,part.split('/')))
            else:
                a,_,b=part.partition('^')
                powers[variables[a]]=int(b or 1)
        out+=R.from_dict({tuple(powers):c})
    return out
