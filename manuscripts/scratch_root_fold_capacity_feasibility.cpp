#include <algorithm>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
struct Search{
 int M,K; uint64_t limit,nodes=0,pruned=0,inert=0,terminals=0; bool aborted=false; vector<int> path,witness;
 Search(int m,int k,uint64_t l):M(m),K(k),limit(l){}
 bool visit(int q,const vector<int>&edge,const vector<int>&paid){
  if(aborted)return false;
  if(limit && nodes>=limit){aborted=true;return false;} ++nodes;
  int radius=0; bool finish=true;
  for(int e=1;e<=M;e++){
   int need=edge[e]==0?0:(edge[e]%2?1:2);
   if(paid[e]+need>K){++pruned;return false;}
   if(paid[e]+edge[e]>K)finish=false;
   radius=max(radius,edge[e]);
  }
  if(finish){witness=path;witness.push_back(1);return true;}
  if(q<3){++terminals;return false;}
  if(q>=2*radius+1){++inert;return visit(q-2,edge,paid);}
  vector<int>next=edge,cost=paid;int r=q/2;
  for(int e=1;e<=M;e++){int d=(next[e]+r)/q;cost[e]+=d;next[e]=abs(next[e]-q*d);}
  path.push_back(q);if(visit(q-2,next,cost))return true;path.pop_back();
  return visit(q-2,edge,paid);
 }
 void run(){vector<int>edge(M+1),paid(M+1);iota(edge.begin(),edge.end(),0);
  bool yes=visit(2*M-1,edge,paid);
  cout<<"{\"M\":"<<M<<",\"K\":"<<K<<",\"largest_gap\":"<<2*M-1<<",\"nodes\":"<<nodes<<",\"parity_pruned\":"<<pruned<<",\"inert_deleted\":"<<inert<<",\"terminal_failures\":"<<terminals<<",\"complete\":"<<(aborted?"false":"true")<<",\"feasible\":"<<(yes?"true":"false")<<",\"word\":[";
  for(size_t i=0;i<witness.size();++i){if(i)cout<<",";cout<<witness[i];}cout<<"]}\n";
 }
};
int main(int argc,char**argv){if(argc<3)return 2;int M=atoi(argv[1]),K=atoi(argv[2]);uint64_t limit=argc>3?strtoull(argv[3],nullptr,10):0;if(M<1||K<0)return 2;Search(M,K,limit).run();}
