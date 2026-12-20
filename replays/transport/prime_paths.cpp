#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <vector>
#include <set>
#include <iostream>
#include <fstream>
#include <cmath>
#include <numeric>
#include <random>
#include <map>
#include <string>
using namespace std;
using Count=long long;
template<class T> void addto(T &a,const T&b){for(auto &entry:b)a[entry.first]+=entry.second;}
struct Ends{
 Count N=0,sumJ=0;
 void operator+=(const Ends& a){N+=a.N;sumJ+=a.sumJ;}
};
struct Step{
 Count dz=0,dj=0;
 void operator+=(const Step& a){dz+=a.dz;dj+=a.dj;}
};
struct Counts{
 map<array<int,4>,Ends> ends; // type, v, Z, W
 map<array<int,4>,Step> steps; // type, v, Z, path_step
 map<array<int,3>,Count> pairs; // U1 U2 C
 map<array<int,4>,Count> twocells; // C>0, kernel sign, X, Y
 Count trials=0;
 void merge(const Counts& b){
  addto(ends,b.ends);addto(steps,b.steps);addto(pairs,b.pairs);addto(twocells,b.twocells);
  trials+=b.trials;
 }
};
struct Panel{int h,r,n,T,N,P; vector<int> prime,col; vector<vector<unsigned char>> sig;
 Panel(int h_,int r_):h(h_),r(r_),n(1<<h),T(int(n*log(double(n)))),N(n/2){
   int Y=h*h*h,lim=500*T;
   vector<bool> ok(lim+1,true);
   for(int a=2;a<=lim&&(a<=2*Y||int(col.size())<T);a++)if(ok[a]){
      if(a<=lim/a)for(int j=a*a;j<=lim;j+=a)ok[j]=false;
      if(a>Y && a<=2*Y)prime.push_back(a);
      else if(a%32==17 && int(col.size())<T) col.push_back(a);
   }
   P=prime.size();assert(int(col.size())==T && P>=h+1+r && r>=1 && r<=h-1);
   sig.resize(P);
   #pragma omp parallel for schedule(dynamic)
   for(int i=0;i<P;i++){
       vector<int> sq(prime[i]);
       for(int a=1;a<prime[i]/2+1;a++)sq[(a*a)%prime[i]]=1;
       sig[i].resize(T);for(int j=0;j<T;j++)sig[i][j]=sq[col[j]%prime[i]];
   }
 }
};
int ksign(int u,int v){
 // K with lambda=1, evaluated after multiplying by (u+1)(v+1).
 Count val=Count(u?u:-1)*(v?v:-1);
 if(u==v)val+=1+(u>0?Count(u+1)*(v+1):0);
 if(u+1==v)val-=v+1;
 if(v+1==u)val-=u+1;
 return (val>0)-(val<0);
}
struct Snap{
 vector<array<int,4>> cell,shared0,shared1;
 Snap(int N):cell(N),shared0(N),shared1(N){}
};
int get(const array<int,4>& z,int t,int slot) {
 if(t==0) return z[2*slot]+z[2*slot+1];
 return z[0]+z[1]+z[2]+z[3]-z[slot];
}
void probe(const Panel& p, const vector<int>& ord, Counts& acc){
 const int h=p.h,r=p.r,T=p.T,N=p.N;
 vector<Snap> ss;ss.reserve(r+1);
 for(int j=0;j<=r;j++)ss.emplace_back(N);
 for(int i=0;i<T;i++){
   int a=0,delta=0;
   for(int j=0;j<h-1;j++){
      int bit=p.sig[ord[j]][i];a|=bit<<j;
      if(j<r) delta|=(bit^p.sig[ord[h+1+j]][i])<<j;
   }
   int c=2*p.sig[ord[h-1]][i]+p.sig[ord[h]][i],b=a^delta;
   for(int j=0;j<=r;j++){
      int y=a^(delta&((1<<j)-1));
      ++ss[j].cell[y][c];
      if(y==a)++ss[j].shared0[y][c];
      if(y==b)++ss[j].shared1[y][c];
   }
 }
 for(int back=0;back<2;back++){
   int l=back?r:0, u=back?0:r;
   auto &old=ss[l].cell;auto &fresh=ss[u].cell;
   int U=0,V=0,C=0;
   map<int,int> counts1,counts2;
   map<array<int,2>,int> eq;
   for(int y=0;y<N;y++){
      auto& z=old[y];int a=(z[0]+z[1]==0)+(z[2]+z[3]==0),b=(z[0]+z[2]==0)+(z[1]+z[3]==0);
      U+=a;V+=b;C+=a&&b?min(a,b):0;
      int pa[2]={fresh[y][0]+fresh[y][1],fresh[y][2]+fresh[y][3]};
      int qa[2]={fresh[y][0]+fresh[y][2],fresh[y][1]+fresh[y][3]};
      for(int x:pa)++counts1[x];
      for(int x:qa)++counts2[x];
      for(int x:pa)for(int z2:qa)++eq[{x,z2}];
   }
   acc.pairs[{U,V,C}]++;
   int ks=ksign(U,V);
   for(auto [x,c1]:counts1)for(auto [y,c2]:counts2){
     Count co=Count(c1)*c2-eq[{x,y}];assert(co>=0);
     if(co)acc.twocells[{int(C>0),ks,x,y}]+=co;
   }
   for(int y=0;y<N;y++)for(int t=0;t<2;t++)for(int z=0;z<(t?4:2);z++){
      int X=get(old[y],t,z),Y=get(fresh[y],t,z);
      int v=t?-1:U-(X==0);
      int J=get(back?ss[u].shared1[y]:ss[u].shared0[y],t,z);
      assert(J<=X && J<=Y && (t||v>=0));
      auto& e=acc.ends[{t,v,X,Y}];e.N++;e.sumJ+=J;
      int prev=X,hits=X;
      for(int j=1;j<=r;j++){
        auto &s=ss[back?r-j:j];
        int nt=get(s.cell[y],t,z), nj=get(back?s.shared1[y]:s.shared0[y],t,z);
        auto &b=acc.steps[{t,v,X,j}];b.dz+=nt-prev;b.dj+=nj-hits;
        prev=nt;hits=nj;
      }
      assert(prev==Y && hits==J);
   }
   acc.trials++;
 }
}
unsigned draw(mt19937 &r,unsigned n) {unsigned x;do{x=r();}while(x<unsigned(-n)%n);return x%n;}
template<class K>void key(ostream& out,const Panel& p,const Counts& a,const K& k){
   out<<p.h<<','<<p.r<<','<<p.P<<','<<p.T<<','<<a.trials;
   for(auto u:k)out<<','<<u;
}
void run(int h,int r,int trials,ostream&out,ostream&steps,ostream&pairs,ostream&two){
   Panel p(h,r);
   int slots=h+1+r;
   if(!trials){trials=1;for(int j=0;j<slots;j++)trials*=p.P-j;}
   Counts acc;
   #pragma omp parallel
   {
    Counts local;
    #pragma omp for schedule(dynamic,32)
    for(int rep=0;rep<trials;rep++){
      vector<int> v(p.P);iota(v.begin(),v.end(),0);
      mt19937 gen(0x20d3b653u+unsigned(h)*10000019u+rep);int idx=rep;
      for(int j=0;j<slots;j++){
        int w=h<=4?idx%(p.P-j):int(draw(gen,p.P-j));
        idx/=p.P-j;
        swap(v[j],v[j+w]);
      }
      probe(p,v,local);
    }
    #pragma omp critical
    acc.merge(local);
   }
   assert(acc.trials==2*trials);
   for(auto& [k,v]:acc.ends){key(out,p,acc,k);out<<','<<v.N<<','<<v.sumJ<<'\n';}
   for(auto& [k,v]:acc.steps){key(steps,p,acc,k);steps<<','<<v.dz<<','<<v.dj<<'\n';}
   for(auto& [k,v]:acc.pairs){key(pairs,p,acc,k);pairs<<','<<v<<'\n';}
   for(auto& [k,v]:acc.twocells){key(two,p,acc,k);two<<','<<v<<'\n';}
   cerr<<"h="<<h<<" injected paths="<<trials<<" pool="<<p.P<<" T="<<p.T<<" last="<<p.col.back()<<"\n";
}
int main(){
 ofstream out("ends.csv"),steps("steps.csv"),pairs("pairs.csv"),two("two.csv");
 assert(out&&steps&&pairs&&two);
 out<<"h,r,P,T,orientations,face,v,Z,W,count,sumJ\n";
 steps<<"h,r,P,T,orientations,face,v,Z,j,sumDeltaZ,sumDeltaJ\n";
 pairs<<"h,r,P,T,orientations,U,V,C,count\n";
 two<<"h,r,P,T,orientations,overlap,kernelSign,X,Y,count\n";
 run(3,2,0,out,steps,pairs,two);run(4,1,0,out,steps,pairs,two);
 run(8,3,4096,out,steps,pairs,two);run(10,4,3072,out,steps,pairs,two);
 run(12,4,2048,out,steps,pairs,two);run(14,4,1024,out,steps,pairs,two);
}
