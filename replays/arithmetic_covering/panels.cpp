#include <algorithm>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <vector>
#include <numeric>
#include <map>
#include <random>
#include <set>
using namespace std;
using i64=long long;
struct Table {
 int h,Y,n,T,P,N; vector<int> p,l; vector<vector<unsigned char>> f;
 Table(int h): h(h),Y(h*h*h),n(1<<h),T(int(n*log(double(n)))),N(n/2){
  int lim=400*T+5000;
  vector<bool> ok(lim+1,true);
  for(int x=2;x<=lim && (x<=2*Y||int(l.size())<T);++x)if(ok[x]){
   if(x<=lim/x)for(int j=x*x;j<=lim;j+=x)ok[j]=false;
   if(Y<x&&x<=2*Y)p.push_back(x);
   else if(x%32==17&&int(l.size())<T)l.push_back(x);
  }
  P=p.size();assert(int(l.size())==T&&P>h);
  for(int v:p){
   vector<unsigned char> sq(v);for(int a=1;a<=v/2;a++)sq[a*a%v]=1;
   vector<unsigned char> row;row.reserve(T);
   for(int a:l)row.push_back(sq[a%v]);f.push_back(std::move(row));
  }
 }
 void core(vector<int> g,int rep) const {
  int M=P-h+1,A=max(1,int(log2(double(h)))),L=2;
  vector<int> pre(T),cnt(N),still,small;vector<int> u;vector<vector<int>> hits;
  for(int j:g)for(int i=0;i<T;i++)pre[i]=pre[i]*2+f[j][i];
  for(int a:pre)cnt[a]++;
  i64 S=0;for(int z:cnt)if(z<=A)S+=1LL<<(A-z);
  for(int j=0;j<P;j++)if(find(g.begin(),g.end(),j)==g.end())still.push_back(j);
  assert(int(still.size())==M);
  int minparent=*min_element(cnt.begin(),cnt.end()); long long low=0;
  int t0=int(n*log(h)*.5);
  for(int j:still){
   vector<int> ones(N),early(n),v;
   for(int i=0;i<T;i++){
    ones[pre[i]]+=f[j][i];
    if(i<t0)early[2*pre[i]+f[j][i]]++;
   }
   low+=count(early.begin(),early.end(),0);
   for(int y=0;y<N;y++){
    if(ones[y]==0)v.push_back(y);
    if(ones[y]==cnt[y])v.push_back(y);
   }
   u.push_back(v.size());hits.push_back(std::move(v));
  }
  map<int,int> hist; for(auto z:u)hist[z]++;
  i64 pairs=0,shared=0,bounded=0,oriented=0,same=0,empty=0,hole=0,hitMass=0;
  for(int a=0;a<M;a++){
   hole+=u[a]; empty+=u[a]==0;
   for(int b=0;b<M;b++)if(a!=b){
    ++pairs;int i=0,k=0,c=0;auto &x=hits[a];auto &y=hits[b];
    while(i<u[a]&&k<u[b]){
     if(x[i]<y[k])++i;else if(y[k]<x[i])++k;
     else{c++;++i;++k;}
    }
    shared+=c>0; bounded+=c>0&&u[a]<=L;
    oriented+=c>0&&u[a]==1;
    same+=c>0&&u[a]==u[b];
    hitMass+=c;
   }
  }
  assert(pairs==i64(M)*(M-1));
  cout<<h<<','<<Y<<','<<P<<','<<T<<','<<l.back()<<','<<rep<<','<<M<<','<<A<<','<<S<<','<<minparent
      <<','<<pairs<<','<<shared<<','<<bounded<<','<<oriented<<','<<same<<','<<hitMass<<','<<hole<<','<<empty<<','<<t0<<','<<low<<',';
  for(auto [z,c]:hist)cout<<z<<'='<<c<<'|';
  cout<<'\n';
 }
};
uint32_t randu(mt19937&g,uint32_t m){uint32_t x;do{x=g();}while(x<uint32_t(-m)%m);return x%m;}
void run(int h,int trials){
 Table t(h);vector<int> v(t.P);iota(v.begin(),v.end(),0);
 if(!trials){
  vector<int> g(h-1);iota(g.begin(),g.end(),0);int rep=0;
  for(;;){
   t.core(g,rep++);int a=h-2;while(a>=0&&g[a]==t.P-(h-1)+a)a--;
   if(a<0)break;++g[a];for(int i=a+1;i<h-1;i++)g[i]=g[i-1]+1;
  }
 }else{
  mt19937 gen(199073u+773u*h);
  for(int j=0;j<trials;j++){
   iota(v.begin(),v.end(),0);
   for(int i=0;i<h-1;i++)swap(v[i],v[i+randu(gen,t.P-i)]);
   vector<int> g(v.begin(),v.begin()+h-1);
   t.core(g,j);
  }
 }
 cerr<<"h="<<h<<" P="<<t.P<<" T="<<t.T<<" last="<<t.l.back()<<"\n";
}
int main(){
 cout<<"h,Y,P,T,last,core,M,A,scaledLoad,minParent,pairs,shared,bounded2,one,same,sharedIncidences,holes,complete,earlyT,earlyU,frequency\n";
 run(3,0); run(4,0); run(8,160); run(10,96); run(12,48); run(14,32);
}
