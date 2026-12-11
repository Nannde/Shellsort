// UNREGISTERED exact max_INPUT E_WORD for one triangular macroband.
// Uses306 marked-rank paths; sums SAME random word law before maximization.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;using i64=long long;using Mask=uint32_t;
int main(int argc,char**argv){
    if(argc!=2)return 2;int H=stoi(argv[1]);if(H<1||H>7)return 3;
    int N=2*H,states=1<<N;
    vector<vector<int>>orders;vector<int>order(H);iota(order.begin(),order.end(),0);
    do{orders.push_back(order);}while(next_permutation(order.begin(),order.end()));
    vector<vector<pair<int,int>>>gates;
    for(auto&word:orders){vector<pair<int,int>>v;for(int d:word)for(int i=0;i<H-d;++i)v.push_back({i,H+i+d});gates.push_back(v);}
    vector<i64>reward((size_t)states*N);
    for(Mask I=0;I<(Mask)states;++I){
        for(auto&word:gates){
            Mask low=I;Mask markers[14];
            for(int r=0;r<N;++r)markers[r]=(I>>r&1)?0:(Mask(1)<<r);
            for(auto [i,j]:word){
                bool ilow=(low>>i)&1,jlow=(low>>j)&1;
                if(!ilow && jlow){
                    Mask moving=markers[i];
                    for(Mask bits=moving;bits;bits&=bits-1){int u=__builtin_ctz(bits);++reward[(size_t)I*N+u];}
                    markers[j]=moving;markers[i]=0;low^=(Mask(1)<<i)|(Mask(1)<<j);
                }else if(!ilow && !jlow){
                    markers[i]|=markers[j];markers[j]=0;
                }
            }
        }
    }
    vector<i64>dp(states);vector<int>choice(states,-1);
    for(int I=states-2;I>=0;--I){
        i64 best=-1;
        for(int u=0;u<N;++u)if(!(I>>u&1)){
            i64 value=reward[(size_t)I*N+u]+dp[I|(1<<u)];
            if(value>best){best=value;choice[I]=u;}
        }
        dp[I]=best;
    }
    vector<int>input(N),rankpath;int I=0;
    for(int rank=0;rank<N;++rank){int u=choice[I];input[u]=rank;rankpath.push_back(u);I|=1<<u;}
    i64 check=0;
    for(auto&word:gates){auto a=input;for(auto [i,j]:word)if(a[i]>a[j]){swap(a[i],a[j]);++check;}}
    if(check!=dp[0])return 4;
    cout<<"{\"H\":"<<H<<",\"N\":"<<N<<",\"wordCount\":"<<orders.size()
        <<",\"rankStates\":"<<states<<",\"exactMaxInputSumWordMoves\":"<<dp[0]<<",\"worstExpectedInput\":[";
    for(int r=0;r<N;++r){if(r)cout<<',';cout<<input[r];}
    cout<<"],\"rankPath\":[";for(int r=0;r<N;++r){if(r)cout<<',';cout<<rankpath[r];}
    cout<<"],\"scope\":\"Exact max_INPUT E_WORD in ONE macroband at this finite H; no all-H upper or complete sorting claim\"}\n";
}
