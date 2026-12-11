#include <algorithm>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
struct Search{
 int M,K;uint64_t limit,nodes=0,dead=0;bool aborted=false;vector<int>path{1},witness;
 Search(int m,int k,uint64_t l):M(m),K(k),limit(l){}
 bool visit(int top,const vector<int>&A){
  if(aborted)return false;
  if(limit&&nodes>=limit){aborted=true;return false;}++nodes;
  int f=1;while(f<=M&&A[f]<=K)++f;
  if(f>M){witness=path;reverse(witness.begin(),witness.end());return true;}
  int lo=top==1?3:top+4,hi=min(2*f-1,2*M-3);
  if(lo>hi){++dead;return false;}
  for(int q=hi;q>=lo;q-=2){
   vector<int>B(M+1);int r=q/2;
   for(int e=0;e<=M;e++){int d=(e+r)/q;B[e]=d+A[abs(e-q*d)];}
   path.push_back(q);if(visit(q,B))return true;path.pop_back();if(aborted)return false;
  }
  return false;
 }
 void run(){vector<int>A(M+1);iota(A.begin(),A.end(),0);bool yes=visit(1,A);
  cout<<"{\"M\":"<<M<<",\"K\":"<<K<<",\"nodes\":"<<nodes<<",\"dead\":"<<dead<<",\"complete\":"<<(aborted?"false":"true")<<",\"feasible\":"<<(yes?"true":"false")<<",\"word\":[";
  for(size_t i=0;i<witness.size();i++){if(i)cout<<",";cout<<witness[i];}cout<<"]}\n";
 }
};
int main(int argc,char**argv){if(argc<3)return 2;int M=atoi(argv[1]),K=atoi(argv[2]);uint64_t lim=argc>3?strtoull(argv[3],nullptr,10):0;Search(M,K,lim).run();}
