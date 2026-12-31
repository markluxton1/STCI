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
 init();h.clear();lab.clear();
 int nh;cin>>nh;
 for(int i=0;i<nh;i++){
 string u;cin>>u;vec vv; for(int&a:vv)cin>>a;add(vv,u);}
 int a=atoi(argv[1]), b=atoi(argv[2]), c=atoi(argv[3]), n=atoi(argv[4]), wid=atoi(argv[5]);
 int choice=atoi(argv[6]);int hits=0;
 int i=0,j=1,k=2;
 if(choice){ i=0;j=2;k=1; }
 mt19937 rng(6454+wid+a+2*b+3*c);
 vec N1=b*b*x[0][0]+a*a*x[j][j]-2*a*b*x[0][j],N2=c*c*x[0][0]+a*a*x[k][k]-2*a*c*x[0][k];
 vector<int>active;
 set<vector<int>>seen;
 for(int rep=0;rep<n;rep++){
 vec v; for(int&q:v)q=int(rng()%(wid*2+1))-wid;
 v[0]=a*a;v[ind[0][j]]=a*b;v[ind[j][j]]=b*b;v[ind[0][k]]=a*c;v[ind[k][k]]=c*c;
 if(!v[9])continue;
 if(v[ind[j][k]]==b*c||v[ind[j][k]]==-b*c)continue;
 active.clear();
 for(int idx=0;idx<h.size();idx++)if(!dot(h[idx],v))active.push_back(idx);
 if(active.empty()||active.size()>20)continue;
 basis M;
 for(auto idx:active)M.push(h[idx]);
 if(M.n>=7)continue;
 if(!M.push(N1)||M.push(N2))continue;
 int z=M.n-1;
 basis W; for(auto idx:active)W.push(h[idx]); if(!W.push(N2))continue;
 auto [mn,hy]=countZ(v);
 if(mn!=2||hy!=0)continue;
 if(!seen.insert(active).second)continue;
 M.push(x[0][0]);M.push(x[0][1]);M.push(x[0][2]);
 if(M.n-z-2<1)continue;
 int n1=M.n;
 basis P; for(auto idx:active)P.push(h[idx]);P.push(x[0][0]);P.push(N1);
 vec A1=b*x[0][0]-a*x[0][1],A2=c*x[0][0]-a*x[0][2];
 bool f1=P.push(A1);bool f2=P.push(A2);
 if(f1&&!f2){
    auto fold=[&](const vec&v){array<double,10> y;for(int h=0;h<10;h++)y[h]=v[h];
    basis B;for(auto idx:active)B.push(h[idx]);B.push(x[0][0]);
    for(int h=0;h<10;h++)if(B.a[h][h]){double d=y[h];for(int z=h;z<10;z++)y[z]-=d*B.a[h][z];}return y;};
    auto W1=fold(N1),W2=fold(N2),X=fold(A1),Y=fold(A2);
    double l=0;int ix=0;for(int h=0;h<10;h++)if(abs(W1[h])>1e-7){ix=h;l=W2[h]/W1[h];break;}
    bool good=false;
    for(int h=0;h<10;h++){
    double r=X[h]-W1[h]/W1[ix]*X[ix],s=Y[h]-W1[h]/W1[ix]*Y[ix];if(abs(s*s-l*r*r)>1e-7)good=true;
    }
    if(!good)continue;
 }

 print(v,active,z,M.n-z-2,choice,"hit");
 if(++hits>1200)break;
 }
}
