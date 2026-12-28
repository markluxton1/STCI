#pragma once
#include <flint/fmpq_poly.h>
#include <cassert>
#include <iostream>
#include <fstream>
#include <map>
#include <array>
#include <vector>
#include <string>
#include <utility>
#include <stdexcept>
using namespace std;
struct Q {
    fmpq_poly_t p;
    Q(long v=0){fmpq_poly_init(p); if(v)fmpq_poly_set_si(p,v);}
    ~Q(){fmpq_poly_clear(p);}
    Q(const Q& n):Q(){fmpq_poly_set(p,n.p);}
    Q(Q&& n):Q(){fmpq_poly_swap(p,n.p);}
    Q& operator=(Q n){fmpq_poly_swap(p,n.p); return *this;}
    bool zero()const{return fmpq_poly_is_zero(p);}
    long deg()const{return fmpq_poly_degree(p);}
    static Q var(){Q t; fmpq_poly_set_coeff_si(t.p,1,1);return t;}
    Q operator-()const{Q t;fmpq_poly_neg(t.p,p);return t;}
    Q operator+(const Q& b)const{Q t;fmpq_poly_add(t.p,p,b.p);return t;}
    Q operator-(const Q& b)const{Q t;fmpq_poly_sub(t.p,p,b.p);return t;}
    Q operator*(const Q& b)const{Q t;fmpq_poly_mul(t.p,p,b.p);return t;}
    Q operator/(long n)const{Q t;fmpq_poly_scalar_div_si(t.p,p,n);return t;}
    Q& operator+=(const Q& b){fmpq_poly_add(p,p,b.p);return *this;}
    Q& operator-=(const Q& b){fmpq_poly_sub(p,p,b.p);return *this;}
    Q exquo(const Q& b)const{Q q,u;fmpq_poly_divrem(q.p,u.p,p,b.p);assert(u.zero());return q;}
    Q gcd(const Q& b)const{Q q;fmpq_poly_gcd(q.p,p,b.p);return q;}
    string str()const{char* s=fmpq_poly_get_str_pretty(p,"t"); string out(s); flint_free(s);return out;}
};
inline Q square;
struct K{
    Q a,b;
    K(long n=0):a(n),b(0){}
    K(Q a0,Q b0=0):a(move(a0)),b(move(b0)){}
    bool zero()const{return a.zero()&&b.zero();}
    K operator-()const{return {-a,-b};}
    K operator+(const K& q)const{return {a+q.a,b+q.b};}
    K operator-(const K& q)const{return {a-q.a,b-q.b};}
    K operator*(const K& q)const{
        if(b.zero())return {a*q.a,a*q.b}; if(q.b.zero())return {a*q.a,b*q.a};
        return {a*q.a+b*q.b*square,a*q.b+b*q.a};
    }
    K operator/(long q)const{return {a/q,b/q};}
    K& operator+=(const K& q){a+=q.a;b+=q.b;return *this;}
    K& operator-=(const K& q){a-=q.a;b-=q.b;return *this;}
    Q norm() const{return a*a-b*b*square;}
    string str() const{return "("+a.str()+")+u*("+b.str()+")";}
};
struct Z{
    using Pair=pair<int,int>;
    map<Pair,K> terms;
    Z(long n=0){if(n) terms[{0,0}]=K(n);}
    Z(K q,int z=0,int m=0){if(!q.zero()) terms[{z,m}]=move(q);}
    bool zero()const{return terms.empty();}
    void add(Pair key,const K& q){
        if(q.zero())return;
        auto r=terms.try_emplace(key,q);
        if(!r.second){r.first->second+=q;if(r.first->second.zero())terms.erase(r.first);}
    }
    Z operator-()const{Z t;for(auto& [k,c]:terms)t.terms[k]=-c;return t;}
    Z& operator+=(const Z& q){for(auto& [k,c]:q.terms)add(k,c);return *this;}
    Z operator+(const Z& q)const{Z t=*this;return t+=q;}
    Z operator-(const Z& q)const{Z t=*this;return t+=(-q);}
    Z operator*(const Z& q)const{
        Z t;for(auto& [k,c]:terms)for(auto& [j,b]:q.terms)t.add({k.first+j.first,k.second+j.second},c*b);
        return t;
    }
    Z operator/(long n)const{Z t;for(auto& [k,c]:terms)t.terms[k]=c/n;return t;}
    Z shift(int n)const{Z t;for(auto& [k,c]:terms)t.terms[{k.first+n,k.second}]=c;return t;}
    Z lo()const{Z t;for(auto& [k,c]:terms)if(k.first>=0)t.terms[k]=c;return t;}
    Z coeff(int n)const{Z t;for(auto& [k,c]:terms)if(k.first==n)t.terms[{0,k.second}]=c;return t;}
    K scalar(int n)const{auto it=terms.find({n,0});return it==terms.end()?K(0):it->second;}
    Z deriv(int n=0)const{Z t;for(auto& [k,c]:terms)if(k.first+n)t.terms[{k.first-1,k.second}]=c*K(k.first+n);return t;}
    Z divS(const Z& S)const{
        // S = s0+s1*z+...; exponent of s0 is k.second mod 8
        Z q=*this,a;
        for(int i=5;i>0;i--){
            Z h;
            for(auto& [k,c]:q.terms)if(k.second%8==i)h.terms[{k.first,k.second-1}]=c;
            q=q-h*S;a+=h;
        }
        assert(q.zero());
        return a;
    }
    void write(ostream& out)const{
        out<<terms.size()<<"\n";
        for(auto& [k,c]:terms)out<<k.first<<" "<<k.second<<" "<<c.a.str()<<" "<<c.b.str()<<"\n";
    }
    void info()const{
        Q g;
        int d=-1;
        for(auto& [k,c]:terms){g=g.gcd(c.a);g=g.gcd(c.b);d=max<int>(d,max(c.a.deg(),c.b.deg()));}
        cerr<<terms.size()<<" terms max deg "<<d<<" gcd deg "<<g.deg()<<"\n";
    }
};
inline Z power(Z v,int n){Z t(1);while(n-->0)t=t*v;return t;}
struct Jet {
    array<Z,6> c;
    Jet(Z q=Z(0)){c[0]=move(q);}
    static Jet Y(){Jet t;t.c[1]=Z(1);return t;}
    Z& operator[](int i){return c[i];}
    Jet operator-()const{Jet t;for(int i=0;i<6;i++)t.c[i]=-c[i];return t;}
    Jet& operator+=(const Jet& q){for(int i=0;i<6;i++)c[i]+=q.c[i];return *this;}
    Jet operator+(const Jet& q)const{Jet t=*this;return t+=q;}
    Jet operator-(const Jet& q)const{Jet t=*this;return t+=(-q);}
    Jet operator*(const Jet& q)const{
        Jet t;for(int i=0;i<6;i++)for(int j=0;j<6-i;j++)if(!c[i].zero()&&!q.c[j].zero())t[i+j]+=c[i]*q.c[j];return t;
    }
    Jet operator*(const Z& q)const{Jet t;for(int i=0;i<6;i++)if(!c[i].zero())t.c[i]=c[i]*q;return t;}
    Jet operator/(long n)const{Jet t;for(int i=0;i<6;i++)t.c[i]=c[i]/n;return t;}
    Jet shift(int n)const{Jet t;for(int i=0;i<6;i++)t.c[i]=c[i].shift(n);return t;}
};
inline int choose(int n,int k){
    if(k<0||k>n)return 0;int a=1;for(int i=1;i<=k;i++)a=a*(n-i+1)/i;return a;
}
