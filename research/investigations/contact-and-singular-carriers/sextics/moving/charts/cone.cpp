#include "ring.hpp"
struct Dir{K a,c,b,d;};
struct Change{Jet W,Y,P;};
struct Graph {
    Z a,c,b,d,det,A,S,T;
    int degA,degS;
    Jet lower,upper;
    vector<Z> conditions;
    Graph(const Dir& D,Z A,int e):a(D.a),c(D.c),b(D.b),d(D.d),det(a*d-b*c),A(move(A)),degA(e),degS(7-2*e){
        int m=1;
        for(int i=0;i<=degS;i++){S+=Z(K(1),i,m);m*=8;}
        T=this->A*S;
    }
    Change trans(){
        Jet var=Jet::Y();
        Jet U=var*(a+c.shift(1))-lower*(c*S),V=var*(b+d.shift(1))-lower*(d*S);
        Jet L=-(U+V.shift(1)*Z(3)/2).shift(-4),R=V.shift(-3);
        Jet Y=var-lower*S.shift(-1);
        Jet W,P=lower;
        array<Jet,6> lp,rp;
        lp[0]=Jet(Z(1));rp[0]=Jet(Z(1));
        for(int i=1;i<6;i++){lp[i]=lp[i-1]*L;rp[i]=rp[i-1]*R;}
        for(int k=1;k<=5;k++){
            W+=((L+R)*lp[k-1])*(power(det,k)*power(T,k-1)).shift(-1);
            if(k<2) continue;
            Jet uk=lp[k],vk=lp[k]*Z(2-3*(k+1))-(R*lp[k-1])*Z(3*k);
            for(int j=0;j<=k;j++){
                Jet mode=rp[j]*lp[k-j];
                uk+=mode*Z(-choose(3,j)*choose(k-j+2,2));
                vk+=mode*Z(choose(4,j)*choose(k-j+3,3));
            }
            uk=uk.shift(-3)/2;vk=vk.shift(-4);
            Z common=power(det,k-2)*power(T,k-2);
            Y+=(vk*a-uk*b)*(common*T).shift(6);
            P+=(uk*(d+b.shift(-1))-vk*(c+a.shift(-1)))*(common*A).shift(8);
        }
        P=P-(W*Y)*A.shift(2);
        return {W,Y,P};
    }
    Z deriv(const Z& u,int n,int k){
        Z change=S*A.deriv()*Z(n-1+k)+A*S.deriv()*Z(n-2+k);
        return (change*u-T*u.deriv(6*n-8)).shift(2);
    }
    void step(int n){
        auto [W,Y,P]=trans();
        Z gap=P[n];
        assert(lower[n].zero());
        Jet powY=Y;
        for(int j=2;j<n;j++){
            powY=powY*Y;
            Z u=upper[j];
            Jet basis=powY;
            int fac=1;
            for(int k=0;k<=n-j;k++){
                gap=gap-basis[n]*u/fac;
                if(k<n-j){u=deriv(u,j,k);basis=basis*W;fac*=k+1;}
            }
        }
        lower[n]=-gap.lo();upper[n]=gap+lower[n];
        int exp=6*n-8-(n-1)*degA-(n-2)*degS;
        for(int j=1;j<exp;j++){Z f=gap.coeff(-j);if(n==2)assert(f.zero());else conditions.push_back(f);}
        cerr<<"n="<<n<<" ";gap.info();
    }
    void run(ostream& out,bool detcheck=true){
        for(int i=2;i<=5;i++)step(i);
        if(detcheck){
        Z delta=upper[4]*upper[4]-upper[3]*upper[5]-lower[4]*lower[4]+lower[3]*lower[5];
        Z obs=A*delta.divS(S);
        for(int i=1;i<=10-degA;i++)conditions.push_back(obs.coeff(-i));
        }
        for(auto& f:conditions){f.info();f.write(out);}
        for(int i=2;i<=5;i++){lower[i].write(out);upper[i].write(out);}
    }
};
int main(int argc,char**argv){
    string mode=argc>1?argv[1]:"gen";
    Q t=Q::var();K e(0,1);Dir dir;
    if(mode=="cone1"||mode=="cone3"||mode=="cone3ex"){
        dir={K(2),K(1),K(2),K(4)};
        ofstream out(mode+".dat");
        Z z(K(1),1);
        if(mode=="cone1"){
            Graph g(dir,Z(1)-z,1);g.run(out);
        }else if(mode=="cone3"){
            Z M=Z(K(1),0,64)+Z(K(1),1,1024)+Z(K(1),2,16384);
            Graph g(dir,Z(1)+(z-Z(1))*M,3);g.run(out);
        }else{
            Z P=z-Z(K(t));
            Graph g(dir,power(P,3),3);g.S=g.S*P;g.T=g.S*g.A;g.degS=2;g.run(out,false);
        }
        return 0;
    }
    if(mode=="gen"){
        Q D0=(t*t-t*10+52)*2;
        square=(t-2)*(t-2)*(t-8)*D0;
        dir={K(D0),(K(D0)-e)/2,K(D0)+e,K((t+4)*(t+4)*4)};
    } else if(mode=="endpoint"){
        square=-2;
        dir={K(0),(K(1)-e)/2,K(1)+e,K(1)};
    } else if(mode=="vzero"){
        square=0;dir={K(0),K(1),K(-2),K(1)};
    } else throw invalid_argument(mode);
    Graph test(dir,Z(1),1);
    auto change=test.trans();
    Z jump=change.P[2];
    auto [a,c,b,d]=dir;
    K p=a*d;
    K i3=-a*(p*2+c*c*36+c*b*16+b*b*3)/4;
    K i2=-(c*2+b)*(p*8+c*c*12+c*b*4+b*b*3)/8;
    K i1=-d*(p*2+c*c*12+c*b*16+b*b*9)/8;
    assert((jump.scalar(-3)-i3).zero()&&(jump.scalar(-2)-i2).zero()&&(jump.scalar(-1)-i1).zero());
    assert((i3*i1-i2*i2).zero()&&!i1.zero());
    Z A=Z(i2)-Z(i1,1);
    Graph graph(dir,A,1);
    ofstream out(mode+".dat");
    graph.run(out);
    return 0;
}
