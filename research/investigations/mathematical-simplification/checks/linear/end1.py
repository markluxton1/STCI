from defects import *
for mat,first in [((27,518,983,1),6),((0,14,982,1),5),((0,1,-2,1),3)]:
 assert check(mat,{1:1},1,first)==0
assert check((2,pow(4,-1,p),pow(2,-1,p),1),{0:-2,1:1},1,5)==0
