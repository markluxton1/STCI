from shift import *
ford='xx xw xz zw zz yz yw yy ww xy'.split()
fw=fw0(ford)
gs[0]=5
if __name__=='__main__':
 if sys.argv[1]=='P':p=calcP(fw,4)
 else:p=ccat(fw)
 pickle.dump(p,open('swap'+sys.argv[1]+'.pkl','wb'))
 stat(p)
