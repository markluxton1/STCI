#include <bits/stdc++.h>
using namespace std;
using vec=array<int,10>;
using matrix=vector<vec>;
using M4=array<array<int,4>,5>;
vec operator+(vec a,const vec& b){for(int i=0;i<10;i++)a[i]+=b[i];return a;}
vec operator-(vec a,const vec& b){for(int i=0;i<10;i++)a[i]-=b[i];return a;}
vec operator*(int b,vec a){for(int i=0;i<10;i++)a[i]*=b;return a;}
int dot(const vec&a,const vec&b){return inner_product(a.begin(),a.end(),b.begin(),0);}
vec x[4][4];int ind[4][4];
matrix h;vector<string> lab;
void add(vec a,string s){h.push_back(a);lab.push_back(s);}
void init(){
 int t=0;
 for(int i=0;i<4;i++)for(int j=i;j<4;j++){
 ind[i][j]=ind[j][i]=t; x[i][j][t]=x[j][i][t]=1;t++;
 add(x[i][j],to_string(i)+to_string(j));}
 for(int i=0;i<4;i++)for(int j=0;j<4;j++)for(int k=j+1;k<4;k++){
 add(x[i][j]-x[i][k],"r"+to_string(i)+to_string(j)+to_string(k));
 }
 for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)add(x[i][i]+x[j][j]-2*x[i][j],"c"+to_string(i)+to_string(j));
 for(int i=0;i<4;i++)for(int j=0;j<4;j++)if(j!=i)for(int k=j+1;k<4;k++)if(k!=i) add(x[i][i]-x[i][j]-x[i][k]+x[j][k],"q"+to_string(i)+to_string(j)+to_string(k));
 vec a=x[0][1]+x[2][3],b=x[0][2]+x[1][3],c=x[0][3]+x[1][2];
 add(2*a-b-c,"s1");add(2*b-a-c,"s2");add(2*c-a-b,"s3");
 for(int i=0;i<10;i++)for(int j=i+1;j<10;j++){
  vec r=h[i]-h[j];if(find(h.begin(),h.end(),r)==h.end())add(r,"d"+lab[i]+lab[j]);
 }
 for(int i=0;i<10;i++)for(int j=i+1;j<10;j++)add(h[i]+h[j],"p"+lab[i]+lab[j]);

}
struct basis{
 double a[10][10]={};int n=0;
 bool push(const vec&v){
 double y[10];for(int i=0;i<10;i++)y[i]=v[i];
 for(int i=0;i<10;i++)if(abs(y[i])>1e-7){
 if(a[i][i]==0){for(int j=i;j<10;j++)a[i][j]=y[j]/y[i];n++;return true;}
 double u=y[i];for(int j=i+1;j<10;j++)y[j]-=u*a[i][j];
 }
 return false;
 }
};
int D3(const M4&B,int a,int b,int c,int i,int j,int k){
 return B[a][i]*(B[b][j]*B[c][k]-B[b][k]*B[c][j])-B[a][j]*(B[b][i]*B[c][k]-B[b][k]*B[c][i])+B[a][k]*(B[b][i]*B[c][j]-B[b][j]*B[c][i]);
}
pair<int,int> countZ(const vec&v){
 M4 A{};int z=0,y=0;
 for(int i=0;i<4;i++)for(int j=0;j<4;j++)A[i][j]=v[ind[i][j]];
 for(int i=0;i<4;i++)A[4][i]=1;
 for(int a=0;a<4;a++)for(int b=a+1;b<4;b++)for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)if(4*a+b<=4*i+j&& A[a][i]*A[b][j]==A[a][j]*A[b][i])z++;
 for(int a=0;a<4;a++)for(int b=a+1;b<4;b++)for(int c=b+1;c<5;c++)for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)for(int k=j+1;k<4;k++)if(c==4||a*16+b*4+c<=i*16+j*4+k){
 if(!D3(A,a,b,c,i,j,k)){if(c==4)y++;else z++;}}
 for(int a=0;a<5;a++){
 int r[4],j=0;for(int i=0;i<5;i++)if(i!=a)r[j++]=i;
 int r0=r[0],r1=r[1],r2=r[2],r3=r[3];
 if(A[r0][0]*D3(A,r1,r2,r3,1,2,3)-A[r0][1]*D3(A,r1,r2,r3,0,2,3)+A[r0][2]*D3(A,r1,r2,r3,0,1,3)-A[r0][3]*D3(A,r1,r2,r3,0,1,2)==0){if(a==4)z++;else y++;}}
 return {z,y};
}
void print(vec v,vector<int>&l,int n,int t,int m, string what){
 auto [z,y]=countZ(v);
 cout<<what<<" r"<<n<<" l"<<l.size()<<" wrank"<<t<<" on"<<m<<" z"<<z<<","<<y<<"  ";
 for(int u:v)cout<<u<<" ";cout<<": ";for(int j:l)cout<<lab[j]<<' ';cout<<endl;
}

int main(int argc,char**argv){
 init();int b=atoi(argv[1]),a=atoi(argv[2]),signs=atoi(argv[3]); vector<int> vals;
 for(int j=4;j<argc;j++)vals.push_back(atoi(argv[j]));
 int n=vals.size();
 vec tan=b*b*x[0][0]+a*a*x[1][1]-(2*a*b)*x[0][1];int d=0;
 vec v={a*a,a*b,0,0,b*b,0,0,0,0,0};
 vector<int> act;unordered_set<string> seen;
 for(int k:vals)for(int l:vals)for(int m:vals)for(int p:vals)for(int q:vals)for(int g:vals)for(int e:vals){
  if(k>l)continue;
  v[2]=k;v[3]=l;v[5]=m;v[6]=p;v[7]=q;v[8]=g;v[9]=e;
  if((int)count(v.begin(),v.end(),0)!=1)continue;
  auto [z,y]=countZ(v);if(z!=1||y!=0)continue;
  act.clear();
  for(int i=0;i<76;i++)if(!dot(h[i],v))act.push_back(i);
  if(act.size()<4)continue;
  basis A; for(int u:act)A.push(h[u]);
  if(A.n>8||A.push(tan))continue;
  int r=A.n;
  basis B=A;
  if(!B.push(a*x[0][1]-b*x[0][0]))continue;
  string st="";for(int i:act)st+=char(i+48);
  if(!seen.insert(st).second)continue;
  for(int i=76;i<(int)h.size();i++)if(!dot(h[i],v)){A.push(h[i]);act.push_back(i);}
  int sr=A.n;
  int flag=A.push(a*x[0][1]-b*x[0][0]);
  print(v,act,r,sr,flag,"case");
  if(d++>2000)return 0;
 }
}
