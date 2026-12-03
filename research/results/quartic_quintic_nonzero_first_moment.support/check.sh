#!/bin/sh
# Run with Singular on PATH: sh check.sh

if ! result=$(Singular -q 2>&1 <<'SINGULAR'
LIB "primdec.lib";
ring R=0,(z,x,y,w),dp;

proc require(int condition, string message)
{
  if (!condition)
  {
    print("FAIL: " + message);
    quit;
  }
}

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
require(size(decomposition)==2,"number of primary components");
int plusCount=0;
int minusCount=0;
int j;
ideal primaryComponent, primeSupport;
for (j=1; j<=size(decomposition); j++)
{
  primaryComponent=std(decomposition[j][1]);
  primeSupport=std(decomposition[j][2]);
  if (size(reduce(primeSupport,plusSupport))==0 &&
      size(reduce(plusSupport,primeSupport))==0)
  {
    require(mult(primaryComponent)==12,"degree of C+ primary component");
    plusCount++;
  }
  else
  {
    require(size(reduce(primeSupport,minusSupport))==0 &&
            size(reduce(minusSupport,primeSupport))==0,"support of second component");
    require(mult(primaryComponent)==8,"degree of C- primary component");
    minusCount++;
  }
}
require(plusCount==1 && minusCount==1,"both marked supports occur");
print("PASS: 3[C+] + 2[C-], total degree 20");
quit;
SINGULAR
); then
    printf '%s\n' "$result" >&2
    exit 1
fi

if [ "$result" != 'PASS: 3[C+] + 2[C-], total degree 20' ]; then
    printf '%s\n' "$result" >&2
    exit 1
fi
printf '%s\n' "$result"
