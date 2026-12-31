-- Certificates for research/synthesis/translate_incidence_and_attracting_strata.md
-- Run: M2 --script research/computations/translate_incidence_checks_2026_11_05.m2
R=QQ[x0,x1,x2,x3];
q=x0*x3-x1*x2; A=x1^3-x0^2*x2; B=x1^2*x3-x0*x2^2; D=x2^3-x1*x3^2;
IC=ideal(q,A,B,D);
-- (1) rank of I_C(a) -> H^0(O_{C_beta}(a)) = dim (R/(I_C cap I_Cbeta))_a - (4a+1)
-- C_beta = [s^4: b1 s^3t: b2 st^3: b3 t^4]; upper bound 4a-5 from order-3 contact at both ends.
tr=(b1,b2,b3)->map(R,R,{x0,x1/b1,x2/b2,x3/b3});
print "rank table: a, beta, (U,V)=(b2/b1^3,b3/b1^4), rank, 4a-5";
for a from 2 to 7 do for bb in {(2,3,5),(1,1,2),(1,2,1),(2,8,16)} do (
  U=bb#1/bb#0^3; V=bb#2/bb#0^4;
  r=hilbertFunction(a,intersect(IC,(tr bb)(IC)))-hilbertFunction(a,IC);
  print (a,bb,(U,V),r,4*a-5));
-- (2) exponent data (Delta_2,Delta_3) of eigen-binomials in the character lattice M of B=T/T_C
--     (u=x0^2x2/x1^3, v=x0^3x3/x1^4); |det| = length of Sigma(F,G)=ker(B->Gm^2).
delta=(e)->(e#2,e#3);  -- e = alpha-alpha' in Z^4 with sum 0 and weight 0
det2=(e,f)->(delta(e))#0*(delta(f))#1-(delta(e))#1*(delta(f))#0;
print ("char2 (4,4):", det2({-3,4,0,-1},{-1,0,4,-3}));
print ("char3 (3,4):", det2({-2,3,-1,0},{1,0,-4,3}));
for p in {7,11,13} do (
  (b,c)=if p%4==3 then (1,(p-3)//4) else (3,(p-9)//4); a=2*b+3*c;
  print ("p="|toString p|" (4,p):", det2({1,0,-4,3},{a,-p,b,c})));
for N in {25} do (
  (a,b)=(7,1); -- N=3a+4b=25
  print ("N="|toString N|" (4,N):", det2({-3,4,0,-1},{-b,-a,N,-(2*a+3*b)})));
-- (3) the char-0 mu_4 pair: Sigma = {v=1,u^4=1}: four reduced translates (degrees 4,4,8 over QQ)
F=x1^4-x0^3*x3; G=x2^4-x0*x3^3;
L=primaryDecomposition ideal(F,G);
print apply(L,i->(degree i,dim i,i==radical i));
print (degree ideal(F,G));
