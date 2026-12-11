// Exhaustive FP2/3 search without profile memoization. Budget => UNKNOWN.
#include <algorithm>
#include <chrono>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
#include <unordered_set>
#include <string>
using namespace std;
int M,K,best=0;
uint64_t nodes=0,limit;
double seconds;
chrono::steady_clock::time_point started;
vector<int> bestword,solution;
vector<pair<int,vector<uint8_t>>> known;
uint64_t dominated=0;
unordered_set<string> visited;
uint64_t memo_skips=0;
struct Exhausted{};
bool dfs(int q,const vector<uint8_t>& A,vector<int>& word){
  ++nodes;
  if(nodes>limit || ((nodes&4095)==0 && chrono::duration<double>(chrono::steady_clock::now()-started).count()>seconds))throw Exhausted{};
  int bad=1;while(bad<=M && A[bad]<=K)++bad;
  if(bad-1>best){best=bad-1;bestword=word;}
  if(bad>M){solution=word;return true;}
  vector<uint8_t>B(M+1);
  // Larger choices first; exhaustive order only, no changed pruning rule.
  for(int p=min(2*bad-1,2*M-1);p>q;p-=2){
    int r=(p-1)/2;
    // At r+1 the new action is 1+A[r]. Every later larger odd gap
    // fixes r+1; violating the cap here is permanently unrepairable.
    if(A[r]>=K)continue;
    for(int e=0;e<=M;++e){int d=(e+r)/p;B[e]=min(K+1,d+(int)A[abs(e-p*d)]);}
    // After a leading p-fold the entire profile is determined by p and
    // the values on its centered fixed interval. Pack those values exactly.
    string signature;
    for(int byte=0;byte<4;++byte)signature.push_back(char((p>>(8*byte))&255));
    for(int e=0;e<=min(M,r);++e)signature.push_back(char(B[e]));
    if(!visited.insert(signature).second){++memo_skips;continue;}
    bool drop=false;
    for(const auto& candidate:known){
      if(candidate.first>=p)continue;
      bool below=true;
      for(int e=0;e<=M;++e)if(candidate.second[e]>B[e]){below=false;break;}
      if(below){drop=true;break;}
    }
    if(drop){++dominated;continue;}
    word.push_back(p);
    if(dfs(p,B,word))return true;
    word.pop_back();
  }
  return false;
}
void printword(const vector<int>&w){cout<<'[';for(int i=(int)w.size()-1;i>=0;--i){cout<<w[i];if(i)cout<<',';}cout<<']';}
int main(int argc,char**argv){
  if(argc!=5)return 2;
  M=atoi(argv[1]);K=atoi(argv[2]);seconds=atof(argv[3]);limit=strtoull(argv[4],nullptr,10);
  if(M<1||K<1||K>254||seconds<=0)return 2;
  vector<uint8_t>A(M+1);for(int e=0;e<=M;++e)A[e]=min(K+1,e);
  known.push_back({1,A});
  for(int q=3;q<2*M;q*=3){
    vector<uint8_t>B(M+1);int r=(q-1)/2;
    const auto&old=known.back().second;
    for(int e=0;e<=M;++e){int d=(e+r)/q;B[e]=min(K+1,d+(int)old[abs(e-q*d)]);}
    known.push_back({q,B});
  }
  vector<int>w{1};started=chrono::steady_clock::now();const char*status;
  try{status=dfs(1,A,w)?"FEASIBLE":"INFEASIBLE";}catch(Exhausted&){status="UNKNOWN";}
  cout<<"{\"M\":"<<M<<",\"K\":"<<K<<",\"status\":\""<<status<<"\",\"nodes\":"<<nodes<<",\"maximum_feasible_prefix_seen\":"<<best<<",\"best_word\":";
  printword(bestword);cout<<",\"solution\":";printword(solution);
  cout<<",\"dominated_prunes\":"<<dominated<<",\"memo_skips\":"<<memo_skips<<",\"memo_states\":"<<visited.size()<<",\"seconds\":"<<chrono::duration<double>(chrono::steady_clock::now()-started).count()<<"}\n";
}
