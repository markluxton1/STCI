#include <iostream>
#include <fstream>
#include <vector>
#include <array>
#include <utility>
using namespace std;
using I=long long;
constexpr int p=65521, N=50;
struct Term{int n,x,y,v;};
vector<Term> H[N]; int M[N][N],cp[35],fp[35];
int qpow(int a,int e=p-2){I r=1;for(;e;e>>=1,a=I(a)*a%p)if(e&1)r=r*a%p;return r;}
void input(){
 ifstream S("form.dat");
 for(auto &row:H){
  int t; S>>t;
  for(int i=0;i<t;i++){
    int n,x,y; I v; S>>n>>x>>y>>v;
    row.emplace_back(Term{n,x,y,int((v%p+p)%p)});
  }
 }
}
int ev(int c,int f){
 cp[0]=fp[0]=1;
 for(int i=1;i<35;i++){cp[i]=I(cp[i-1])*c%p;fp[i]=I(fp[i-1])*f%p;}
 for(int i=0;i<N;i++){
   I u[N]={};
   for(auto a:H[i]) u[a.n]+= I(a.v)*cp[a.x]*fp[a.y];
   for(int j=0;j<N;j++) M[i][j]=u[j]%p;
 }
 I det=1;
 for(int j=0;j<N;j++){
  int k=j;for(;k<N&&!M[k][j];k++);
  if(k==N)return 0;
  if(k!=j){swap(M[k],M[j]);det=-det;}
  int a=qpow(M[j][j]); det=det*M[j][j]%p;
  for(int k=j+1;k<N;k++){
    int m=I(M[k][j])*a%p;
    if(!m)continue;
    for(int l=j+1;l<N;l++)M[k][l]=(M[k][l]-I(m)*M[j][l])%p;
  }
 }
 return (p+det)%p;
}
vector<int> interpolate(vector<int> y){
 int n=y.size();
 for(int i=1;i<n;i++){
   int v=qpow(i);
   for(int j=n-1;j>=i;j--) y[j]=I(y[j]-y[j-1])*v%p;
 }
 for(int i=n-2;i>=0;i--) for(int j=i;j<n-1;j++)y[j]=(y[j]-I(i)*y[j+1])%p;
 for(auto&v:y)v=(v+p)%p;
 return y;
}
int main(int argc,char**argv){
 input();
 int n=argc>1?atoi(argv[1]):520;
 if(argc>2){
  vector<vector<int>> W(n,vector<int>(n));
  for(int i=0;i<n;i++){
    for(int j=0;j<n;j++) W[i][j]=ev(i,j);
    W[i]=interpolate(W[i]);
  }
  for(int i=0;i<n;i++)for(int j=0;j<i;j++)swap(W[i][j],W[j][i]);
  for(int i=0;i<n;i++){
    auto z=interpolate(W[i]); for(int j=0;j<n;j++)if(z[j])cout<<j<<" "<<i<<" "<<z[j]<<"\n";
  }
  return 0;
 }
 for(auto v:vector<array<int,4>>{{32761,1,32761,2},{32761,1,32761,0},{32761,1,32761,20},{32761,1,32761,-1}}){
  vector<int> y;for(int i=0;i<n;i++)y.push_back(ev(v[0]+i*v[1],v[2]+i*v[3]));
  y=interpolate(y);
  while(y.size()&&!y.back())y.pop_back();
  cout<<int(y.size())-1<<" ";for(int r:y) cout<<r<<",";cout<<"\n";
 }
}
