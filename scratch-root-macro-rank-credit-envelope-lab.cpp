// UNREGISTERED exact marginal marked-rank envelope, not compatible total max.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;using i64=long long;using Mask=uint32_t;
int main(int argc,char**argv){
 if(argc!=2)return 2;int H=stoi(argv[1]);if(H<1||H>7)return 3;
 int N=2*H,states=1<<N;
 vector<vector<pair<int,int>>>words;vector<int>order(H);iota(order.begin(),order.end(),0);
 do{vector<pair<int,int>>g;for(int d:order)for(int i=0;i<H-d;++i)g.push_back({i,H+i+d});words.push_back(g);}
 while(next_permutation(order.begin(),order.end()));
 vector<i64>reward((size_t)states*N);
 for(Mask I=0;I<(Mask)states;++I)for(auto&gates:words){
  Mask low=I,markers[14];for(int r=0;r<N;++r)markers[r]=(I>>r&1)?0:Mask(1)<<r;
  for(auto [i,j]:gates){bool ilow=low>>i&1,jlow=low>>j&1;
   if(!ilow&&jlow){Mask moving=markers[i];for(Mask b=moving;b;b&=b-1)++reward[(size_t)I*N+__builtin_ctz(b)];
    markers[j]=moving;markers[i]=0;low^=(Mask(1)<<i)|(Mask(1)<<j);
   }else if(!ilow&&!jlow){markers[i]|=markers[j];markers[j]=0;}
  }
 }
 vector<i64>maxima(N,-1);vector<int>bestMask(N),bestPosition(N);
 for(int I=0;I<states;++I){int rank=__builtin_popcount((unsigned)I);
  for(int u=0;u<N;++u)if(!(I>>u&1)){i64 value=reward[(size_t)I*N+u];if(value>maxima[rank]){
    maxima[rank]=value;bestMask[rank]=I;bestPosition[rank]=u;}}
 }
 cout<<"{\"H\":"<<H<<",\"N\":"<<N<<",\"wordCount\":"<<words.size()<<",\"rows\":[";
 for(int rank=0;rank<N;++rank){if(rank)cout<<',';
  cout<<"{\"rank\":"<<rank<<",\"maxCreditSum\":"<<maxima[rank]<<",\"lowMask\":"<<bestMask[rank]
      <<",\"markedInitialPosition\":"<<bestPosition[rank]<<'}';}
 cout<<"],\"scope\":\"Finite exact per-rank marginal envelopes; their maxima need not share one input\"}\n";
}
