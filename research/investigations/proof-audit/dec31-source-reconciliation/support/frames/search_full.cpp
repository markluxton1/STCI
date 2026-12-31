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
 init();int job=atoi(argv[1]),sa=atoi(argv[2]),sb=atoi(argv[3]),N=atoi(argv[4]),wid=atoi(argv[5]);
 int i=0,j=1,k=job==0?0:job==1?0:2,l=job==0?1:job==1?2:3;
 vec aa=x[i][k],bb=x[i][l],cc=x[j][k],dd=x[j][l];
 mt19937 g(1234321+job+N+wid);vector<int> active;int best[4]={99,99,99,99};int hits=0;int mode=atoi(argv[6]);
int llim=mode==0?76:h.size();
 for(int r=0;r<N;r++){
 vec v;for(int&u:v)u=int(g()%(wid*2+1))-wid;
 int a=sa,b=sb,c=job?int(g()%(wid*2+1))-wid:sb;int d=job?b*c:sb*sb;
 if(job==0){a=sa*sa;b=sb*sa;c=sb*sa;}else{if(!c||c==1||c==-1)continue;c*=sa;}
 v[ind[i][k]]=a;v[ind[i][l]]=b;v[ind[j][k]]=c;v[ind[j][l]]=d;
 active.clear();for(int h0=0;h0<llim;h0++)if(!dot(v,h[h0]))active.push_back(h0);
 if(active.size()<2||active.size()>20)continue;
 basis A; for(int u:active)A.push(h[u]);
 if(A.n>7)continue;
 vec tan=d*aa+a*dd-c*bb-b*cc;
 if(A.push(tan))continue;
 int n=A.n;A.push(aa);A.push(bb);A.push(cc);A.push(dd);int rank=A.n-n;
 if(rank<2)continue;
 if(job){
  if(rank==2){
   basis M;for(int u:active)M.push(h[u]); bool s1=M.push(a*bb-b*aa);bool s2=M.push(a*cc-c*aa);
   if(!s1||s2)continue;
  }
 }
 auto [z,y]=countZ(v);
 int scores[4]={100*(z-1)+10*n+(int)active.size(),100*(z+y-1)+10*n+(int)active.size(),10*(z-1)+(int)active.size(),10*(z+y-1)+(int)active.size()};
 bool pr=false;for(int ix=0;ix<4;ix++)if(scores[ix]<best[ix]){pr=true;best[ix]=scores[ix];}
 if(pr||((z==1&&y==0)&&hits++<35))print(v,active,n,rank,job,"ex");
 }
}
