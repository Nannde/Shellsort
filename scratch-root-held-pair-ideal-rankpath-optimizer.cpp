// Bounded held-H ideal-domain variant of401 shared CURRENT-state evaluator.
// One original H-sorted input, exact WORD mean; finite only, not all-H theorem.
#include <algorithm>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <limits>
#include <numeric>
#include <stdexcept>
#include <vector>
using U=uint32_t;using Z=uint64_t;
struct Limit{};
struct Solver{
 int H,N;U leftmask,ideals;Z scale=1,states=0,transitions=0;double limit;
 std::vector<U>power,encode,low;std::vector<Z>memo;
 std::chrono::steady_clock::time_point start=std::chrono::steady_clock::now();
 static constexpr Z missing=std::numeric_limits<Z>::max();
 Solver(int h,double seconds):H(h),N(2*h),leftmask((U(1)<<h)-1),limit(seconds){
  ideals=1;for(int i=0;i<H;i++){power.push_back(ideals);ideals*=3;scale*=i+1;}
  encode.resize(U(1)<<H);for(U s=1;s<encode.size();s++){U t=s&(s-1);encode[s]=encode[t]+power[__builtin_ctz(s^t)];}
  low.resize(ideals);for(U code=0;code<ideals;code++){U t=code,b=0;for(int i=0;i<H;i++,t/=3){int v=t%3;if(v)b|=U(1)<<i;if(v==2)b|=U(1)<<(H+i);}low[code]=b;}
  if(Z(N)*(ideals/3)*sizeof(Z)+Z(ideals)*13>512ULL*1024*1024)throw Limit{};
  memo.assign(size_t(N)*(ideals/3),missing);
 }
 void check(){if(std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count()>limit)throw Limit{};}
 U codeof(U b){U L=b&leftmask,R=b>>H;assert(!(R&~L));return encode[L]+encode[R];}
 Z fee(U b,int pos){U code=codeof(b);assert(!(b>>pos&1));assert(pos<H||((b>>(pos-H))&1));
  U p=power[pos%H];U rest=code%p+p*(code/(3*p));
  size_t index=size_t(pos)*(ideals/3)+rest;if(memo[index]!=missing)return memo[index];states++;if((states&8191)==0)check();
  U up=b|(U(1)<<pos);codeof(up);U L=b&leftmask,R=b>>H,UL=up&leftmask,UR=up>>H;Z sum=0;unsigned active=0;
  for(int d=0;d<H;d++){U m=(U(1)<<(H-d))-1;U sw=(~L)&(R>>d)&m,us=(~UL)&(UR>>d)&m;if(!(sw|us))continue;
   U next=b^sw^(sw<<(H+d)),unext=up^us^(us<<(H+d)),mark=next^unext;
   assert(mark&&!(mark&(mark-1)));assert(!(next&~unext));
   U credit=__builtin_popcount(sw&~us);assert(credit<=1);
   sum+=credit*scale+fee(next,__builtin_ctz(mark));active++;transitions++;
  }
  assert(!active||sum%active==0);return memo[index]=active?sum/active:0;
 }
 void run(){std::vector<Z>dp(ideals);std::vector<int8_t>choice(ideals,-1);
  for(int64_t code=int64_t(ideals)-2;code>=0;code--){if((code&8191)==0)check();U t=U(code);Z best=0;int arg=-1;
   for(int i=0;i<H;i++,t/=3){int digit=t%3;if(digit==2)continue;int z=i+(digit?H:0);Z val=fee(low[code],z)+dp[code+power[i]];if(arg<0||val>best){best=val;arg=z;}}
   dp[code]=best;choice[code]=arg;
  }
  U code=0;std::vector<int>x(N);for(int rank=0;rank<N;rank++){int z=choice[code];assert(z>=0);x[z]=rank;code+=power[z%H];}
  Z g=std::gcd(dp[0],scale);
  std::cout<<"{\"H\":"<<H<<",\"status\":\"exact\",\"numerator\":"<<dp[0]/g<<",\"denominator\":"<<scale/g<<",\"sharedIdealStates\":"<<states<<",\"activeTransitions\":"<<transitions<<",\"input\":[";
  for(int i=0;i<N;i++)std::cout<<(i?",":"")<<x[i];std::cout<<"]}"<<std::endl;
 }
};
int main(int argc,char**argv){
 if(argc==5&&std::string(argv[2])=="--fee"){
  int H=std::stoi(argv[1]),pos=std::stoi(argv[4]);if(H<1||H>15||pos<0||pos>=2*H)return 3;
  U b=U(std::stoul(argv[3]));if(b>=(U(1)<<(2*H)))return 3;
  U mask=(U(1)<<H)-1;if(((b>>H)&~(b&mask))||(b>>pos&1)||(pos>=H&&!(b>>(pos-H)&1)))return 3;
  try{Solver s(H,45);Z f=s.fee(b,pos);std::cout<<"{\"status\":\"exact_fee\",\"H\":"<<H<<",\"low\":"<<b<<",\"marker\":"<<pos<<",\"scaledFee\":"<<f<<",\"scale\":"<<s.scale<<"}"<<std::endl;}
  catch(Limit&){std::cout<<"{\"status\":\"UNKNOWN\",\"reason\":\"explicit resource bound; no value\"}"<<std::endl;}return 0;
 }
 if(argc>4)return 2;
 int lo=argc>1?std::stoi(argv[1]):1,hi=argc>2?std::stoi(argv[2]):12;double seconds=argc>3?std::stod(argv[3]):45;
 if(lo<1||hi>15||lo>hi||seconds<=0)return 2;
 for(int H=lo;H<=hi;H++){try{Solver s(H,seconds);s.run();}catch(Limit&){std::cout<<"{\"H\":"<<H<<",\"status\":\"UNKNOWN\",\"reason\":\"explicit memory/wall bound; no objective\"}"<<std::endl;}}
}
