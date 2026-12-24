// Exact arithmetic for degree-one defects. Coefficient field Q(x,y), y^2=3D(x-1).
#include <NTL/ZZX.h>
#include <array>
#include <vector>
#include <map>
#include <iostream>
#include <algorithm>
#include <cassert>
using namespace NTL;
using namespace std;
// A ring element is (a + y b) / prod(fac[i]^d[i]); all factors are units.
using Den = array<int,6>;
ZZX x(1,1), D=x*x-x+1, E=x*x+2, H=x*x*x+3*x+1, R=3*D*(x-1), J=x+1;
const array<ZZX,6> fac={ZZX(2),ZZX(3),D,E,H,J};
Den vmax(Den a,Den b){for(int i=0;i<6;i++)a[i]=max(a[i],b[i]);return a;}
Den operator+(Den a,Den b){for(int i=0;i<6;i++)a[i]+=b[i];return a;}
Den operator-(Den a,Den b){for(int i=0;i<6;i++)a[i]-=b[i];return a;}
const ZZX& prod(Den d){
 static map<Den,ZZX> mp;
 auto res=mp.emplace(d,ZZX(1));
 ZZX& q=res.first->second;
 if(res.second)for(int i=0;i<6;i++)for(int k=0;k<d[i];k++)q*=fac[i];
 return q;
}
struct F{
 ZZX a,b;Den d{};
 F(long n=0):a(n){}
 F(const ZZX& aa,const ZZX& bb=ZZX(0),Den dd={}):a(aa),b(bb),d(dd){}
 bool zero()const{return IsZero(a)&&IsZero(b);}
 ZZX norm()const{return a*a-R*(b*b);}
 F conj()const{return F(a,-b,d);}
 void trim(){
  if(zero()){d={};return;}
  for(int i=0;i<6;i++)while(d[i]){
   ZZX t,u;
   if(divide(t,a,fac[i])&&divide(u,b,fac[i])){a=t;b=u;--d[i];}else break;
  }
 }
 F scale(Den v)const{if(d==v)return *this;const ZZX& f=prod(v-d);return F(a*f,b*f,v);}
 F& operator+=(const F& v){
  if(v.zero())return *this;
  if(zero()){*this=v;return *this;}
  if(d==v.d){a+=v.a;b+=v.b;return *this;}
  Den w=vmax(d,v.d);if(d!=w)*this=scale(w);
  if(v.d==w){a+=v.a;b+=v.b;}else{const ZZX& f=prod(w-v.d);a+=v.a*f;b+=v.b*f;}
  return *this;
 }
 F operator-()const{return F(-a,-b,d);}
 friend F operator+(F u,const F& v){return u+=v;}
 friend F operator-(F u,const F& v){return u+=-v;}
 friend F operator*(const F& u,const F& v){
  if(u.zero()||v.zero())return F();
  return F(u.a*v.a+R*(u.b*v.b),u.b*v.a+v.b*u.a,u.d+v.d);
 }
 friend F operator/(F u,int n){
  while(n%2==0){u.d[0]++;n/=2;}while(n%3==0){u.d[1]++;n/=3;}assert(n==1);return u;
 }
 // Bareiss exact division, after clearing row denominators.
 F divide_exact(const F& v)const{
  assert(d==Den{} && v.d==Den{});
  if(zero())return F();
  F q=(*this)*v.conj();ZZX n=v.norm();ZZX a1,b1;
  if(!divide(a1,q.a,n)||!divide(b1,q.b,n))abort();
  return F(a1,b1);
 }
};
using Id=array<int,3>; // weight, negative j, t-power
// Jet keys represent t^z e^i h^q j^b with i+2q+3b=weight and i=0 or 1.
// For columns of weights 6..8 only two extra weights can contribute.
int cap=5;
F pole,kp;
struct Jet{
 map<Id,F> m;
 Jet(){}
 explicit Jet(F z,int t=0,int a=0,int j=0){if(!z.zero())m[{a,-j,t}]=z;}
 void trim(){
  for(auto i=m.begin();i!=m.end();){if(i->second.zero())i=m.erase(i);else{i->second.trim();i++;}}
 }
 Jet& operator+=(const Jet& v){for(auto& u:v.m)m[u.first]+=u.second;trim();return *this;}
 friend Jet operator-(Jet u){for(auto& q:u.m)q.second=-q.second;return u;}
 friend Jet operator+(Jet u,const Jet& v){return u+=v;}
 friend Jet operator-(Jet u,const Jet& v){return u+=-v;}
 friend Jet operator*(Jet u,const F& z){for(auto& q:u.m)q.second=q.second*z;u.trim();return u;}
 friend Jet operator*(const F& z,Jet u){return u*z;}
 friend Jet operator/(Jet u,int z){for(auto& q:u.m)q.second=q.second/z;u.trim();return u;}
 friend Jet operator*(const Jet& u,const Jet& v){
  Jet dst;
  for(auto& l:u.m)for(auto& r:v.m){
   auto i=l.first,j=r.first; int a=i[0]+j[0],b=i[1]+j[1],t=i[2]+j[2];
   if(a>cap)continue;
   F c=l.second*r.second;
   // e^2 = (t-pole) h - kp j.
   if((i[0]+i[1])%2 && (j[0]+j[1])%2){
    dst.m[{a,b,t+1}]+=c;dst.m[{a,b,t}]+=-(c*pole);
    if(a<cap)dst.m[{a+1,b-1,t}]+=-(c*kp);
   }else dst.m[{a,b,t}]+=c;
  }
  dst.trim();return dst;
 }
 Jet pw(int i)const{return i==0?Jet(1):(*this)*pw(i-1);}
};
Jet T,W,L,O,N;
void prepare(){
 F a=F(J*J,ZZX(0),{1,0,1}),s=F(ZZX(0),x,{0,0,1}),b=(F(1)+s)/4,c=(F(1)-s)/2;
 F inv=F(8*D,ZZX(0),{0,1,0,0,1});
 pole=F(J*(x+2)*D,J*x,{0,0,1,1});
 kp=F(8*(x+2)*D,8*x,{0,1,0,2});
 F lambda=F(3*(x+2)*D,-3*x,{3,0,1});
 F ipole=F((x+2)*D,-x,{0,0,0,1,0,1});
 F kq=kp*ipole*ipole*ipole;kq.trim();
 assert(((a-b*c)*inv-F(1)).zero());
 assert((lambda*kp-F(1)).zero()&&(pole*ipole-F(1)).zero());
 Jet t(1,1),e(1,0,1),q(1,0,2),j(1,0,3,1),one(1);
 Jet alpha=-3*(t+Jet(F(2)-s))/8;
 Jet m=q*lambda-alpha*(e*e);
 Jet u=(Jet(a)+b*t)*e-(b*inv)*m;
 Jet v=(Jet(c)+t)*e-inv*m;
 Jet Y=t.pw(3)+v; W=t.pw(4)+u+3*t*v/2;
 Jet w0(1,-4),w1=one-W*w0,wi=one;
 for(int i=0;i<5;i++)wi=one+w1*wi;
 wi=wi*w0;
 T=Y*wi;
 Jet U=(t*wi-T.pw(3))/2;
 Jet V=2*wi+T.pw(4)-3*t*wi*T;
 L=inv*((-c)*U+a*V);
 Jet M=(one+c*T)*U-(Jet(b)+a*T)*V;
 F L4=-(a*a*(6*b+F(3)/2)),L5=-3*a*a*a;
 O=kq*(M-(Jet(L4)+L5*T)*(L*L));
 N=(lambda*pole*pole*pole)*((one-pole*T)*O-L*L);
 assert(L.m.begin()->first==Id({1,0,-6}));
 assert(O.m.begin()->first==Id({2,0,-11}));
 assert(N.m.begin()->first==Id({3,-1,-9}));

}
int diag(int a,int b){return 32-9*b-11*((a-3*b)/2)-6*((a-3*b)%2);}
map<Id,Jet> cache;
const Jet& col(int a,int b,int k){
 Id id={a,b,k};
 auto it=cache.find(id);if(it!=cache.end())return it->second;
 int i=(a-3*b)/2,j=(a-3*b)%2;
 Jet out=k?col(a,b,k-1)*T:(W.pw(8)*N.pw(b))*O.pw(i)*L.pw(j);
 if(k==0){
  assert(out.m.begin()->first==Id({a,-b,diag(a,b)}));
  assert((out.m.begin()->second-F(1)).zero());
 }
 return cache.emplace(id,std::move(out)).first->second;
}
using MatrixF=vector<vector<F>>;
MatrixF data(int start){
 cap=8;
 vector<Id> gaps,free;
 for(int a=start;a<=8;a++)for(int b=a/3;b>=0;b--){
  int d=diag(a,b);for(int k=d+1;k<0;k++)gaps.push_back({a,-b,k});
  for(int k=0;k<=d;k++)free.push_back({a,b,k});
 }
 // Only the first 22 opposite sections enter the certificate.
 assert(free.size()==37 && gaps.size()==21);
 free.resize(22);
 MatrixF out;
 for(auto [a,b,k]:free){
  Jet row=col(a,b,k);
  for(auto it=row.m.begin();it!=row.m.end();){
   auto [u,v,z]=it->first;int d=diag(u,-v);
   if(z>=0||z>d||it->second.zero()){++it;continue;}
   F s=-it->second;s.trim();
   for(const auto& [key,val]:col(u,-v,d-z).m)if(key[2]<0)row.m[key]+=s*val;
   assert(it->second.zero());++it;
  }
  vector<F> vals;Den common{};
  for(auto id:gaps){F v=row.m[id];v.trim();vals.push_back(v);common=vmax(common,v.d);}
  for(auto& v:vals){v=v.scale(common);v.d={};}
  out.push_back(vals);

 }
 return out;
}

ZZX reduced(ZZX q){
 if(IsZero(q))return q;
 q=PrimitivePart(q);
 ZZX tmp;
 for(ZZX f:vector<ZZX>{x,D,E,H,J})while(divide(tmp,q,f))q=tmp;
 return q;
}
// The last two entries are the minors with row 21 and row 22 respectively.
void eliminate(MatrixF A){
 const int n=A[0].size(),m=A.size();
 F prev(1);
 for(int j=0;j<n-1;j++){
  assert(!A[j][j].zero());
  F p=A[j][j];
  for(int i=j+1;i<m;i++)for(int k=j+1;k<n;k++){
   F w=A[i][k]*p-A[i][j]*A[j][k];
   A[i][k]=w.divide_exact(prev);
  }
  prev=p;
 }
 ZZX u=reduced(A[20][20].norm());
 ZZX v=reduced(A[21][20].norm());
 ZZX g=GCD(u,v);
 cout<<"norm degrees "<<deg(u)<<" "<<deg(v)<<" and gcd "<<g<<endl;
 assert(deg(u)==766 && deg(v)==766);
 ZZX t=(x-1)*(x-1)*(x-1); assert(g==t*t);
}
int main(){
 prepare();
 eliminate(data(6));
}
