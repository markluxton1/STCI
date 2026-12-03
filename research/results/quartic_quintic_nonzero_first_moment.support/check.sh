#!/bin/sh
# Run with Singular on PATH: sh check.sh

if ! result=$(Singular -q 2>&1 <<'SINGULAR'
LIB "primdec.lib";

proc require(int condition, string message)
{
  if (!condition)
  {
    print("FAIL: " + message);
    quit;
  }
}

proc sameIdeal(ideal left, ideal right)
{
  return(size(reduce(left,right))==0 && size(reduce(right,left))==0);
}

proc checkPair(int collide)
{
  poly HU=z^2*y-x^3;
  poly Hh=y^3-x*w^2;
  poly Qplus=x*y-z*w;
  poly Qminus=x*y+z*w;
  poly F=z*HU-w*Hh+Qplus*Qminus;
  poly G=(x^2+y*w)*HU+(y^2+z*x)*Hh;
  ideal J=F,G;
  ideal completeIntersection=std(J);
  require(dim(completeIntersection)==2,"homogeneous dimension");
  require(mult(completeIntersection)==20,"total degree");

  ideal torusBoundary=z*x*y*w;
  list plusSaturation=sat(ideal(HU,Hh,Qplus),torusBoundary);
  list minusSaturation=sat(ideal(HU,Hh,Qminus),torusBoundary);
  ideal plusSupport=std(plusSaturation[1]);
  ideal minusSupport=std(minusSaturation[1]);
  require(mult(plusSupport)==4,"degree of C+");
  require(mult(minusSupport)==4,"degree of C-");

  list decomposition=primdecGTZ(completeIntersection);
  ideal primaryComponent, primeSupport;
  int j;
  if (collide)
  {
    require(size(decomposition)==1,"one primary component in characteristic two");
    require(sameIdeal(plusSupport,minusSupport),"the two quartics coalesce");
    primaryComponent=std(decomposition[1][1]);
    primeSupport=std(decomposition[1][2]);
    require(sameIdeal(primeSupport,plusSupport),"support of characteristic-two component");
    require(mult(primaryComponent)==20,"degree of sole primary component");
    print("PASS F_2: 5[C_0], total degree 20");
  }
  else
  {
    require(size(decomposition)==2,"two primary components over Q");
    int plusCount=0;
    int minusCount=0;
    for (j=1; j<=size(decomposition); j++)
    {
      primaryComponent=std(decomposition[j][1]);
      primeSupport=std(decomposition[j][2]);
      if (sameIdeal(primeSupport,plusSupport))
      {
        require(mult(primaryComponent)==12,"degree of C+ primary component");
        plusCount++;
      }
      else
      {
        require(sameIdeal(primeSupport,minusSupport),"support of second component");
        require(mult(primaryComponent)==8,"degree of C- primary component");
        minusCount++;
      }
    }
    require(plusCount==1 && minusCount==1,"both marked supports occur");
    print("PASS Q: 3[C+] + 2[C-], total degree 20");
  }
}

ring overQ=0,(z,x,y,w),dp;
checkPair(0);
ring overF2=2,(z,x,y,w),dp;
checkPair(1);
quit;
SINGULAR
); then
    printf '%s\n' "$result" >&2
    exit 1
fi

expected='PASS Q: 3[C+] + 2[C-], total degree 20
PASS F_2: 5[C_0], total degree 20'
if [ "$result" != "$expected" ]; then
    printf '%s\n' "$result" >&2
    exit 1
fi
printf '%s\n' "$result"
