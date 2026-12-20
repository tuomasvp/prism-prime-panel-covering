#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cmath>
#include <iostream>
#include <numeric>
#include <vector>
#include <random>
#include <array>
using namespace std;
using U=uint64_t;
struct mask {
  U lo=0,hi=0;
  void add(int i){if(i<64)lo|=U(1)<<i;else hi|=U(1)<<(i-64);}
  mask operator &(mask r) const {return {lo&r.lo,hi&r.hi};}
  mask operator ^(mask r) const {return {lo^r.lo,hi^r.hi};}
  int count()const{return __builtin_popcountll(lo)+__builtin_popcountll(hi);}
};
struct Stat {
 U faces=0,cur=0,hits=0,stay=0,stayhit=0,swap=0,inside=0,mandatory=0,corner=0,carry=0;
 void add(U f,U g,U k,U z,U zs,U t,U m,U both=0){
  faces+=f;cur+=g;hits+=k;stay+=z;stayhit+=zs;swap+=t;inside+=m;mandatory+=both;
 }
 void merge(const Stat& s){
  add(s.faces,s.cur,s.hits,s.stay,s.stayhit,s.swap,s.inside,s.mandatory);
  corner+=s.corner;carry+=s.carry;
 }
};
constexpr int D=24;
using Table=array<Stat,D>;
void sample(const vector<mask>& rows, mask fixed,mask group,int T,int L,Table &out,int corner){
 int M=rows.size(),u=fixed.count(),s=group.count();
 if(u>L+1)return;
 int g[D+1]={};int total[128]={};
 int f[D+1][128]={};
 for(mask R:rows){
   mask V=R&group;
   int j=u+V.count();if(j<=L+1)++g[j];
   auto scan=[&](U w,int k){while(w){int i=k+__builtin_ctzll(w);total[i]++;if(j<=L+1)f[j][i]++;w&=w-1;}};
   scan(V.lo,0);scan(V.hi,64);
 }
 for(int b=max(0,u-1);b<=min(L,u+s);b++){
   if(!g[b]&&!g[b+1])continue;
   auto &o=out[b];
   U gh=g[b],gj=g[b+1],outside=T-u-s;
   U n=outside*gh+u*gj,k=u*gj,stay=outside*gh*(gh-1)+u*gj*(gj-1),
     sk=u*gj*(gj-1),fresh=u*gj*(M-1);
   auto scan=[&](U w,int offset){while(w){int i=offset+__builtin_ctzll(w);
     U a=f[b+1][i],r=g[b]-f[b][i]+a;
     n+=r;k+=a;stay+=r*(r-1);sk+=a*(r-1);fresh+=r*total[i]-a;
     w&=w-1;}};
   scan(group.lo,0);scan(group.hi,64);
   assert(n==(T-b)*gh+(b+1)*gj && k==(b+1)*gj);
   o.add(gh,n,k,stay,sk,fresh,n-outside*gh,u*gj);
   if(corner){o.corner+=(u+s-b)*gh;o.carry+=(b+1-u)*gj;}
 }
}
unsigned draw(mt19937 &r,unsigned n) {unsigned x;do{x=r();}while(x<unsigned(-n)%n);return x%n;}
void run(int h,int trials){
 int Y=h*h*h,n=1<<h,T=floor(n*log(n)),L=3*T/(2*n),mx=360*T;
 vector<bool> ok(mx+1,true);vector<int> P,C;
 for(int i=2;i<=mx&&(i<=2*Y||int(C.size())<T);i++)if(ok[i]){
   if(i<=mx/i)for(int j=i*i;j<=mx;j+=i)ok[j]=false;
   if(i>Y&&i<=2*Y)P.push_back(i);else if(i%32==17&&int(C.size())<T)C.push_back(i);
 }
 int M=P.size()-h;assert(int(C.size())==T && M>1 && L<D);
 vector<vector<unsigned char>> signs(P.size(),vector<unsigned char>(T));
 #pragma omp parallel for schedule(dynamic)
 for(int i=0;i<int(P.size());i++){
  vector<int> qr(P[i]);for(int x=1;x<=P[i]/2;x++)qr[x*x%P[i]]=1;
  for(int j=0;j<T;j++)signs[i][j]=qr[C[j]%P[i]];
 }
 vector<array<Table,2>> A(trials);
 #pragma omp parallel for schedule(dynamic)
 for(int rep=0;rep<trials;rep++){
  mt19937 gen(0x190d1011U+70001*h+rep);
  vector<int> perm(P.size());iota(perm.begin(),perm.end(),0);
  for(int j=0;j<h;j++)swap(perm[j],perm[j+draw(gen,perm.size()-j)]);
  for(int corner=0;corner<2;corner++){
   int c=h-2+corner;
   vector<vector<int>> fibers(1<<c);
   for(int i=0;i<T;i++){int y=0;for(int z=0;z<c;z++)y=2*y+signs[perm[z]][i];fibers[y].push_back(i);}
   vector<mask> rows(M),neg(M);
   for(const auto& S:fibers){
    assert(S.size()<=128);
    mask full,g[4];
    for(int i=0;i<(int)S.size();i++){
      int j=signs[perm[c]][S[i]];
      if(!corner) j=2*j+signs[perm[c+1]][S[i]];
      full.add(i);g[j].add(i);
    }
    for(int p=0;p<M;p++){
      auto& v=signs[perm[h+p]];mask u;
      for(int i=0;i<int(S.size());i++)if(v[S[i]])u.add(i);
      rows[p]=u;neg[p]=full^u;
    }
    for(int i=0;i<(corner?2:4);i++){
     auto B=corner?g[i]:(full^g[i]);auto F=corner?(full^g[i]):mask{};
     sample(rows,F,B,T,L,A[rep][corner],corner);
     sample(neg,F,B,T,L,A[rep][corner],corner);
    }
   }
  }
 }
 for(int c=0;c<=1;c++)for(int b=0;b<=L;b++){
  Stat s;for(int rep=0;rep<trials;rep++)s.merge(A[rep][c][b]);
  cout<<h<<','<<trials<<','<<M<<','<<T<<','<<c<<','<<b<<','<<s.faces<<','<<s.cur<<','<<s.hits<<','<<s.stay<<','<<s.stayhit<<','<<s.swap<<','<<s.inside<<','<<s.mandatory<<','<<s.corner<<','<<s.carry<<'\n';
 }
 cerr<<"finished "<<h<<'\n';
}
int main(){
 cout<<"h,trials,M,T,corner,b,level,den,hit,stay,stay_hit,swap_hit,eligible,mandatory,excluded_mass,split_hit\n";
 run(8,512);run(10,256);run(12,128);run(14,64);
}
