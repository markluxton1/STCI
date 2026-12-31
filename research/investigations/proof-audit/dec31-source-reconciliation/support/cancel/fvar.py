from new import *
def prep(ford,N):
 fw=[-5**(12-ford.index(k)) for k in A]
 t=ccat(fw,True);p=calcP(fw,2);ch=calcCH(fw);print(N,len(t),len(p),len(ch),flush=True)
 pickle.dump((t,p,ch),open('init'+str(N)+'.pkl','wb'))
F1='xy xw xz zw zz yw yz yy ww xx'.split()
F2='xy zw xx yy zz ww xw xz yw yz'.split()
F3='xx yy zz ww xy xz yz xw yw zw'.split()
if __name__=='__main__':
 n=int(sys.argv[1]);prep([0,F1,F2,F3][n],n)
