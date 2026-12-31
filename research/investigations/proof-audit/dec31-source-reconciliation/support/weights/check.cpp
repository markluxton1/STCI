#include <cstdint>
#include <iostream>
#include <map>
#include <array>
#include <vector>
#include <string>
#include <numeric>
#include <algorithm>
#include <cassert>
using namespace std;
using expkey = uint64_t;
const vector<int> wf = {0,95822412,24942603,13356886,46913810,42868828,39958838,28728463,23756669,83197857};
const vector<int> wg = {73456,19193,0,0,20851,0,0,0,0,0};
const string coords = "xyzw";
const vector<string> quadrics = {"xx","xy","xz","xw","yy","yz","yw","zz","zw","ww"};
vector<string> cubics;
struct Entry { int column; expkey variable; };
vector<vector<Entry>> dataTable;
array<int,8> r;
map<expkey,int> det;
long long totalMatch=0, totalTerms=0;
int nzero=0, nstruct=0, nlowercancel=0, nvanish=0;
map<int,int> counts;
void append(int position, unsigned used, expkey exponent, int sign) {
  if(position==8) {
    totalMatch++;
    det[exponent]+=sign;
    return;
  }
  for(auto [j,v] : dataTable[r[position]]) {
    if(used & (1U<<j)) continue;
    int odd=__builtin_parity(used>>(j+1));
    append(position+1,used|(1U<<j),exponent+v, odd ? -sign : sign);
  }
}
int exponent(expkey e, int i) {return int((e>>(3*i))&7);}
pair<int,int> weight(expkey e) {
  pair<int,int> wt = {};
  for(int i=0;i<10;i++){
    wt.first+=wf[i]*exponent(e,i);
    wt.second+=wg[i]*exponent(e,i+10);
  }
  return wt;
}
int powi(int b,int e){int a=1; for(int i=0;i<e;i++) a*=b; return a;}
int scale(expkey m) {
  // Multiply G by 12 so its coefficients are integers. Each minor is 4-homogeneous in G.
  int result=1;
  for(int i=10; i<20;i++) {
    int value=i==12 ? 24 : (i==15 ? -16 : (i==19 ? 3 : 12));
    result*=powi(value,exponent(m,i));
  }
  return result;
}
void check() {
  det.clear();
  append(0,0,0,1);
  if(det.empty()) nstruct++;
  pair<int,int> low={INT32_MAX,0}, first=low;
  vector<pair<expkey,int>> init;
  int terms=0;
  for(auto [m,c] : det) {
    auto wt=weight(m);
    first=min(first,wt);
    if(!c) continue;
    totalTerms++; terms++;
    if(wt<low) {init.clear(); low=wt;}
    if(wt==low) init.push_back({m,c});
  }
  if(init.empty()){ nzero++; return; }
  if(first<low) nlowercancel++;
  counts[int(init.size())]++;
  long long value=0;
  for(auto [m,c]:init) value+=c*scale(m);
  if(value==0) nvanish++;
  if(init.size()>1) {
    cout << terms << " " << value << " " << low.first << " " << low.second << " ";
    for(int i:r) cout<<i<<",";
    for(auto [m,c] : init) {
      cout<<" "<<c<<"*";
      for(int i=0;i<20;i++) cout << exponent(m,i);
    }
    cout<<"\n";
  }
}
void choose(int start, int count) {
  if(count==8){check();return;}
  for(int i=start;i<=20-(8-count);i++) {r[count]=i; choose(i+1,count+1);}
}
int main(){
  for(char i:coords) for(char j:coords.substr(coords.find(i))) for(char k:coords.substr(coords.find(j))) cubics.push_back(string({i,j,k}));
  for(auto c:cubics) {
    cerr<<c<<" ";
    vector<Entry> e;
    for(int j=0;j<8;j++){
      auto p=c.find(coords[j%4]);
      if(p==string::npos) continue;
      auto q=c;
      q.erase(p,1);
      auto i=find(quadrics.begin(),quadrics.end(),q)-quadrics.begin(); assert(i<10);
      e.push_back({j,1ULL<<(3*(i+10*(j/4)))});
    }
    dataTable.push_back(e);
  }
  cerr<<"\n"; choose(0,0);
  cerr << "match=" << totalMatch << " terms=" << totalTerms << " structural=" << nstruct << " zero=" << nzero << " low canceled=" << nlowercancel << " vanish=" << nvanish << "\n";
  for(auto [size,n]:counts) cerr <<size<<" "<<n<<"\n";
}
