#include <algorithm>
#include <cstdint>
#include <cstdlib>
#include <cstring>
#include <iostream>
#include <string>
#include <unordered_set>
#include <vector>
using namespace std;
int balanced_weight(int e){int w=0;while(e){int d=(e+1)%3-1;e=(e-d)/3;w+=abs(d);}return w;}
struct Search{
 int M,K;uint64_t limit,nodes=0,pruned=0,reserve=0,rigidity=0,dominated=0,memo_hits=0;bool aborted=false;vector<int>path,witness;unordered_set<string>dead;
 Search(int m,int k,uint64_t l):M(m),K(k),limit(l){}
 bool visit(int q,const vector<int>&H){
  if(aborted)return false;if(limit&&nodes>=limit){aborted=true;return false;}++nodes;
  int R=(int)H.size()-1;bool finish=true;
  for(int s=0;s<=R;s++){int need=s==0?0:(s%2?1:2);if(H[s]+need>K){++pruned;return false;}if(H[s]+s>K)finish=false;}
  // Independently proved capacities for a=0..4 only. No level-five assumption.
  const int bad_radius[5]={1,2,5,14,41};
  for(int a=0;a<K&&a<=4;a++)if(R>=bad_radius[a]){
    int b=K-a;bool covered=true;for(int s=1;s<=bad_radius[a];s++)if(H[s]<b){covered=false;break;}
    if(covered){++reserve;return false;}
  }
  bool must_include=false,forbidden=false;
  const int critical[5]={0,1,4,13,40};
  for(int a=1;a<K&&a<=4;a++)if(R>=critical[a]){
   int b=K-a;bool covered=true;for(int u=1;u<=critical[a];u++)if(H[u]<b){covered=false;break;}
   if(!covered)continue;
   for(int u=1;u<=critical[a];u++)if(H[u]+balanced_weight(u)>K){++rigidity;return false;}
   int largest=1;for(int j=1;j<a;j++)largest*=3;
   if(q<largest){++rigidity;return false;}
   for(int coin=1;coin<=critical[a];coin*=3){if(q==coin)must_include=true;if(q>coin&&q<2*coin+1)forbidden=true;}
  }
  if(finish){witness=path;witness.push_back(1);return true;}
  if(q<3)return false;
  if(q==2*R-1){++dominated;return visit(q-2,H);}
  string key(reinterpret_cast<const char*>(&q),sizeof(q));for(int h:H)key.push_back(static_cast<char>(h));
  if(dead.find(key)!=dead.end()){++memo_hits;return false;}
  if(forbidden){if(visit(q-2,H))return true;if(!aborted)dead.insert(move(key));return false;}
  int r=q/2;vector<int>J(min(R,r)+1,-1);
  for(int s=0;s<=R;s++){int d=(s+r)/q;int u=abs(s-q*d);J[u]=max(J[u],H[s]+d);}
  path.push_back(q);if(visit(q-2,J))return true;path.pop_back();if(aborted)return false;
  if(!must_include&&visit(q-2,H))return true;if(aborted)return false;dead.insert(move(key));return false;
 }
 void run(){vector<int>H(M+1,0);bool yes=visit(2*M-1,H);
  cout<<"{\"M\":"<<M<<",\"K\":"<<K<<",\"largest_gap\":"<<2*M-1<<",\"nodes\":"<<nodes<<",\"parity_pruned\":"<<pruned<<",\"reserve_pruned\":"<<reserve<<",\"rigidity_pruned\":"<<rigidity<<",\"dominated_deleted\":"<<dominated<<",\"memo_hits\":"<<memo_hits<<",\"dead_states\":"<<dead.size()<<",\"complete\":"<<(aborted?"false":"true")<<",\"feasible\":"<<(yes?"true":"false")<<",\"word\":[";
  for(size_t i=0;i<witness.size();i++){if(i)cout<<",";cout<<witness[i];}cout<<"]}\n";
 }
};
int main(int argc,char**argv){if(argc<3)return 2;int M=atoi(argv[1]),K=atoi(argv[2]);uint64_t lim=argc>3?strtoull(argv[3],nullptr,10):0;if(M<1||K<0||K>200)return 2;Search(M,K,lim).run();}
