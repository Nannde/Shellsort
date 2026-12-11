// Larger exact IGA instances. Independent cyclic two-sweep min-plus update.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <string>
#include <vector>
using u64=uint64_t;
using u128=__uint128_t;
std::string str(u128 x){if(!x)return "0";std::string s;while(x){s+=char('0'+x%10);x/=10;}std::reverse(s.begin(),s.end());return s;}
u64 inverse(u64 a,u64 H){u64 x=1;for(int j=0;j<6;++j)x*=2-a*x;return x&(H-1);}
void adjoin(std::vector<u64>&w,u64 g,u64 H){
    u64 d=std::gcd(g,H),len=H/d,mask=H-1;
    for(u64 r=0;r<d;++r){u64 pos=r;for(u64 z=0;z<2*len;++z){u64 next=(pos+g)&mask;w[next]=std::min(w[next],w[pos]+g);pos=next;}}
}
void solve(int h,bool preseed){
    u64 H=u64(1)<<h,mask=H-1;int t=0;for(int x=h;x;x>>=1)++t;t=std::max(3,t);
    int k=preseed?t:0;u64 p=(u64(1)<<t)-3,inv=inverse((-p)&mask,H);
    int L=0;u64 power=1;while(power<H){power*=p;++L;}
    std::vector<u64>w(H);for(u64 r=0;r<H;++r)w[r]=r*(H+1);
    int passes=0,seedpasses=0;
    auto acquire=[&](u64 g){if(2*g<w[(2*g)&mask]||3*g<w[(3*g)&mask])throw std::runtime_error("missing parent");if(g<w[g&mask]){adjoin(w,g,H);++passes;}};
    if(k){u64 m=1;while(m*H<H*(H-1))m*=3;m/=3;while(m){for(int v=h-1;v>=h-k;--v)acquire(m*(H+(u64(1)<<v)));m/=3;}}
    seedpasses=passes;u64 c=1;
    for(int j=0;j<L;++j){c=c*inv&mask;for(int v=h-1;v>=0;--v){u64 r=(c<<v)&mask,b=std::max({u64(1),(w[(2*r)&mask]+1)/2,(w[(3*r)&mask]+2)/3});u64 g=r+(b>r?(b-r+H-1)/H:0)*H;acquire(g);}}
    std::vector<u64>basis(h,UINT64_MAX);u64 maxw=0;for(u64 r=1;r<H;++r){basis[__builtin_ctzll(r)]=std::min(basis[__builtin_ctzll(r)],w[r]);maxw=std::max(maxw,w[r]);}
    u128 energy=0;for(int v=0;v<h;++v)energy+=u128(basis[v])*basis[v]-(u128(1)<<(2*v));
    std::cout<<"{\"h\":"<<h<<",\"t\":"<<t<<",\"k\":"<<k<<",\"rows\":"<<L<<",\"preseed_passes\":"<<seedpasses<<",\"passes\":"<<passes<<",\"conductor\":"<<maxw-H+1<<",\"four_variance\":"<<str(energy)<<",\"basis\":[";
    for(int v=0;v<h;++v){if(v)std::cout<<',';std::cout<<basis[v];}std::cout<<"]}"<<std::endl;
}
int main(){for(int h:{6,8,10,12,14,16,18,20,22}){solve(h,false);solve(h,true);}return 0;}
