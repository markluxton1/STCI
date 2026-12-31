from fibration import *
import sys
for N in range(3):
 other=[x for x in A if x not in ['xx','xy']]
 random.seed(123+N)
 random.shuffle(other)
 f2=['xx']+other+['xy']
 fwr=fw0(f2)
 print(f2,flush=True)
 tb=ccat(fwr,True)
 byu(tb)
