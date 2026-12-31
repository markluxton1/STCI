#include <algorithm>
#include <array>
#include <map>
#include <numeric>
#include <vector>
#include <iostream>
#include <iomanip>
#include <cstdlib>
#include <cassert>
#include <cstdint>
using namespace std;
using id = uint64_t;
struct T {id a;int c;};
string s="xyzw";
vector<string> labels;
vector<string> q;
vector<vector<vector<T>>> M;
int N,R;
id fm[10],gm[10];
constexpr id LOW= (1LL<<24)-1, reverse_bits = (63LL<<24);
id priority(id x) {return (x^reverse_bits)&(~LOW);}
int slot(id x,int i){return (x>>(3*(7-i)))&7;}
id var(int i) {return 1LL<<(3*(7-i));}
int idx(string name){return find(q.begin(),q.end(),name)-q.begin();}
int idx(int i,int j){return idx(string{ s[min(i,j)],s[max(i,j)] });}
void build(bool polar){
 if(q.empty())for(int i=0;i<4;i++)for(int j=i;j<4;j++)q.push_back(string{s[i],s[j]});
 vector<string> fs={"xx","xw","xz","zw","zz","yw","yz","yy","ww","xy"};
 vector<string> gs={"xx","yy","xz","yz","ww","xy","xw","yw","zz","zw"};
 for(int i=0;i<10;i++){fm[idx(fs[i])]=1LL<<(3*(19-i));gm[idx(gs[i])]=1LL<<(3*(9-i));}
 N=polar?4:8;R=polar?40:20;
 M.assign(R,vector<vector<T>>(N));
 labels.clear();
 if(polar){
  for(int k=0;k<10;k++)for(int i=0;i<4;i++){
   labels.push_back(q[k]+":"+s[i]);
   for(int j=0;j<4;j++){
    int n=idx(i,j);
    if(k==n) continue;
    int factor=1+(i==j);
    M[4*k+i][j]={{fm[k]+gm[n],factor},{fm[n]+gm[k],-factor}};
   }
  }
 }else{
  for(int i=0;i<4;i++)for(int j=i;j<4;j++)for(int k=j;k<4;k++){
   string a{s[i],s[j],s[k]};int r=labels.size();
   labels.push_back(a);
   for(int l=0;l<4;l++){
    auto p=a.find(s[l]);if(p==string::npos)continue;
    int mn=idx(string(a).erase(p,1));
    M[r][l]={{fm[mn],1}};
    M[r][l+4]={{gm[mn],1}};
   }
  }
 }
}
int ipow(int n,int e){int z=1;while(e--)z*=n;return z;}
using Pol=vector<pair<id,int>>;
string str(Pol p){
 string r;
 for(auto [a,c]:p){
  if(c>0 && r.size())r+="+";
  if(c==-1 && a)r+="-";else if(c!=1||!a)r+=to_string(c);
  for(int i=0;i<4;i++)if(slot(a,i)){r+="uvhb"[i];if(slot(a,i)>1)r+="^"+to_string(slot(a,i));}
 }
 return r;
}
struct record {long long count=0; string witness;};
struct Stats {
 long long total=0,nonzero=0,van=0;
 map<string,record> reduced;
};
map<pair<int,int>,Stats> counts;
int size_,colset;
int rr[8],orig[8];
vector<T> terms;
long long match_count=0;
int masks[8];
void expand(int r, int cc, id x,int v){
 if(!cc){terms.push_back(T{x,v});return;}
 int av=masks[r]&cc;
 while(av){
  int cb=av&-av; av-=cb;
  int j=__builtin_ctz(cb);
  int sig=__builtin_parity(cc&(cb-1)) ? -v:v;
  for(auto [z,cf]:M[rr[r]][j]) expand(r+1,cc^cb,x+z,sig*cf);
 }
}
void one(){
 int ks=0;if(N==4)for(int i=0;i<size_;i++)ks|=1<<(orig[i]/4);
 auto &d=counts[{size_,__builtin_popcount(ks)}];d.total++;
 for(int i=0;i<size_;i++) {
  int w=0;for(int c=0;c<N;c++)if((colset&(1<<c))&&!M[orig[i]][c].empty())w|=1<<c;
  if(!w)return;
  int j=i;
  while(j>0 && __builtin_popcount(masks[j-1])>__builtin_popcount(w)){
   rr[j]=rr[j-1];masks[j]=masks[j-1];--j;
  }
  rr[j]=orig[i];masks[j]=w;
 }
 terms.clear();expand(0,colset,0,1);
 if(terms.empty())return;
 match_count+=terms.size();
 if(terms.size()==1){d.nonzero++;return;}
 sort(terms.begin(),terms.end(),[](auto x,auto y){return (x.a^reverse_bits)>(y.a^reverse_bits);});
 id wt=0;
 Pol out;
 for(size_t i=0;i<terms.size();){
  id x=terms[i].a;if(!out.empty()&&priority(x)!=wt)break;
  int c=0;while(i<terms.size()&&terms[i].a==x)c+=terms[i++].c;
  if(c){wt=priority(x);out.emplace_back(x&LOW,c);}
 }
 if(out.empty())return;
 d.nonzero++;
 if(out.size()==1)return;
 long long ev=0;
 int value[4]={-24,-16,3,-8};
 int mins[4]={4,4,4,4};
 int gcd_c=0;
 for(auto [x,c]:out){
  int power=4;long long a=c;
  for(int i=0;i<4;i++){
   int e=slot(x,i);power-=e;mins[i]=min(mins[i],e);
   a*=ipow(value[i],e);
  }
  assert(power>=0);
  ev+=a*ipow(12,power);
  gcd_c=gcd(gcd_c,c);
 }
 if(ev!=0)return;
 d.van++;
 if(out.front().second<0)gcd_c*=-1;
 for(auto &[x,c]:out){x&=LOW ^ ((1LL<<12)-1);for(int i=0;i<4;i++)x-=mins[i]*var(i);c/=gcd_c;}
 string p=str(out);auto &u=d.reduced[p];u.count++;
 if(u.witness.empty()){
  for(int i=0;i<size_;i++)u.witness+=labels[orig[i]]+" ";
  u.witness+=" | ";for(int j=0;j<N;j++)if((1<<j)&colset)u.witness+=(N==4?string(""):string(j<4?"F":"G"))+s[j%4]+" ";
 }
}
void loop(int pos,int lower){
 if(pos==size_){one();return;}
 for(int r=lower;r<=R-size_+pos;r++){orig[pos]=r;loop(pos+1,r+1);}
}
int main(){
 for(bool polar:{true,false}){
  build(polar);
  for(int k=N;k>=1;k--){
   counts.clear();
   size_=k;for(int c=1;c<(1<<N);c++)if(__builtin_popcount(c)==k){colset=c;loop(0,0);}
   for(auto &[ks,d]:counts){
    cout<<(polar?"polar":"cubic")<<" size "<<ks.first<<" distinct k "<<ks.second<<" total "<<d.total<<" nonzero "<<d.nonzero<<" van "<<d.van<<endl;
    for(auto &[p,rec]:d.reduced)cout<<"   "<<rec.count<<"  "<<p<<"   "<<rec.witness<<endl;
   }
  }
 }
 cout<<"signed terms "<<match_count<<endl;
}
