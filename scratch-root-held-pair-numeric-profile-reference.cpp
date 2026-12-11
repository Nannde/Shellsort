// Independent literal numeric-array orbit; finite attainment only, not global max.
#include <array>
#include <algorithm>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <unordered_map>
using Arr=std::array<uint8_t,32>;using Z=uint64_t;
struct Hash{size_t operator()(const Arr&a)const{Z h=0x9e3779b97f4a7c15ULL;for(int k=0;k<4;k++){Z z=0;for(int j=0;j<8;j++)z|=Z(a[8*k+j])<<(8*j);z^=z>>30;z*=0xbf58476d1ce4e5b9ULL;z^=z>>27;z*=0x94d049bb133111ebULL;h^=z^(z>>31);h=(h<<17)|(h>>47);}return h;}};
struct Limit{};
struct Solve{int H;Z scale=1,states=0,edges=0;std::unordered_map<Arr,Z,Hash>memo;std::chrono::steady_clock::time_point start=std::chrono::steady_clock::now();
 Solve(int h):H(h){for(int i=1;i<=H;i++)scale*=i;}
 Z fee(const Arr&a){auto hit=memo.find(a);if(hit!=memo.end())return hit->second;states++;if(states>2000000||std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count()>40)throw Limit{};
  Z total=0;int active=0;for(int d=1;d<H;d++){Arr b=a;int w=0;for(int i=0;i<H-d;i++)if(b[i]>b[H+i+d]){std::swap(b[i],b[H+i+d]);w++;}
   if(w){total+=Z(w)*scale+fee(b);active++;edges++;}}
  if(active&&total%active)throw 1;Z v=active?total/active:0;memo.emplace(a,v);return v;}
};
int main(int argc,char**argv){if(argc!=2)return 3;std::ifstream in(argv[1]);if(!in)return 3;int H;while(in>>H){if(H<1||H>16)return 3;Arr x{};uint32_t seen=0;for(int i=0;i<2*H;i++){int v;if(!(in>>v)||v<0||v>=2*H||(seen>>v&1))return 3;seen|=uint32_t(1)<<v;x[i]=v;}for(int i=0;i<H;i++)if(x[i]>=x[H+i])return 3;
 try{Solve s(H);Z v=s.fee(x),g=std::gcd(v,s.scale);std::cout<<"{\"H\":"<<H<<",\"status\":\"exact_actual_profile\",\"numerator\":"<<v/g<<",\"denominator\":"<<s.scale/g<<",\"states\":"<<s.states<<",\"transitions\":"<<s.edges<<"}"<<std::endl;}catch(Limit&){std::cout<<"{\"H\":"<<H<<",\"status\":\"UNKNOWN\",\"reason\":\"explicit states/wall cap; no value\"}"<<std::endl;}
}}
