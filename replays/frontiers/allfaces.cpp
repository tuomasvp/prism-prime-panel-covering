// Build with g++ -O3 -march=native -std=c++17 -fopenmp allfaces.cpp -o allfaces
#include <algorithm>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
struct RNG {
  uint32_t s;
  uint32_t operator()(uint32_t k){
    uint32_t x;
    do{
      x=(s+=0x9E3779B9u);
      x=(x^(x>>16))*0x21f0aaadu;
      x=(x^(x>>15))*0x735a2d97u;
      x^=x>>15;
    }while(x<uint32_t(-k)%k);
    return x%k;
  }
};
constexpr int N=96;
struct Stats{
    uint64_t single[N+1]={}, all[N+1]={}, words[N+1]={};
    void add(int b,int c,int d,int e,bool first){
        const int t=b+c+d+e;
        for(int v:{b,c,d,e}){
            int k=min(N,t-v);
            all[k]++;
            if(first) single[k]++;
        }
    }
};
void run(int h,int trials,uint32_t offset){
    int n=1<<h,Y=h*h*h,T=int(n*log(double(n))),limit=360*T;
    vector<int> p,l;
    {
        vector<bool> ok(limit+1,true);
        for(int i=2;i<=limit&&(i<=2*Y||int(l.size())<T);i++)if(ok[i]){
            if(i<=limit/i)for(int j=i*i;j<=limit;j+=i)ok[j]=false;
            if(Y<i&&i<=2*Y)p.push_back(i);
            else if(i%32==17&&int(l.size())<T)l.push_back(i);
        }
    }
    int P=p.size(), M=P-h+1;
    assert(int(l.size())==T && M>1);
    vector<vector<uint8_t>> signs(P);
    #pragma omp parallel for schedule(dynamic)
    for(int j=0;j<P;j++){
        vector<int> qr(p[j]);
        for(int k=1;k<=p[j]/2;k++)qr[(k*k)%p[j]]=1;
        signs[j].resize(T);
        for(int i=0;i<T;i++)signs[j][i]=qr[l[i]%p[j]];
    }
    RNG rng{0x94bb1237u^unsigned(h)^offset}, ext{0x93BD6AC1u^unsigned(h)^offset},ext2{0x19A4F5C7u^unsigned(h)^offset};
    vector<vector<int>> H(trials,vector<int>(P));
    for(auto &o:H){
        iota(o.begin(),o.end(),0);
        for(int i=0;i<h-1;i++)swap(o[i],o[i+rng(P-i)]);
        rng(n/4);
        swap(o[h-1],o[h-1+ext(M)]);
        swap(o[h],o[h+ext2(M-1)]);
    }
    vector<Stats> res(trials);
    #pragma omp parallel for schedule(dynamic)
    for(int a=0;a<trials;a++){
        auto &o=H[a]; auto &r=res[a];
        vector<int> col(T);
        for(int j=0;j<=h;j++){
            const auto &v=signs[o[j]];
            for(int i=0;i<T;i++) col[i]=2*col[i]+v[i];
        }
        vector<int> cells(2*n);
        for(int w:col) ++cells[w];
        for(int bit=1;bit<2*n;bit*=2)
        for(int i=0;i<2*n;i+=2*bit)
        for(int j=i;j<i+bit;j++)
            ++r.words[min(N,cells[j]+cells[j+bit])];
        assert(accumulate(r.words,r.words+N+1,0ULL)==uint64_t(n)*(h+1));
        for(int hi=2;hi<2*n;hi*=2)for(int lo=1;lo<hi;lo*=2){
            for(int block=0;block<2*n;block+=2*hi)
            for(int offset=0;offset<hi;offset+=2*lo)
            for(int j=block+offset;j<block+offset+lo;j++)
                r.add(cells[j],cells[j+lo],cells[j+hi],cells[j+hi+lo],hi==2);
        }
        assert(accumulate(r.all,r.all+N+1,0ULL)==uint64_t(2*n)*h*(h+1)/2);
    }
    for(int b=0;b<=N;b++){
        uint64_t s=0,g=0,w=0;
        for(const auto &r:res){s+=r.single[b];g+=r.all[b];w+=r.words[b];}
        cout<<h<<" "<<trials<<" "<<b<<" "<<s<<" "<<g<<" "<<w<<" "<<P<<"\n";
    }
    for(int i=0;i<trials;i++) cout<<h<<" "<<i<<" -1 "<<res[i].single[0]<<" "<<res[i].all[0]<<" 0 "<<P<<"\n";
    cout.flush();
    cerr<<"completed "<<h<<"\n";
}
int main(int argc, char **argv){
    uint32_t offset=argc>1 ? 0xD19A6E51u:0u;
    run(8,4096,offset);run(10,4096,offset);run(12,2048,offset);
    run(14,1024,offset);run(16,2048,offset);run(18,768,offset);
}
