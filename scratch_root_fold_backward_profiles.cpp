#include <algorithm>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <string>
#include <unordered_set>
#include <vector>
using namespace std;
struct Search{
 int M,K,minArea=1000000000;uint64_t limit,nodes=0,accepted=0;bool aborted=false;
 vector<int>path{1},witness;unordered_set<string>profiles;
 Search(int m,int k,uint64_t l):M(m),K(k),limit(l){}
 void visit(int top,const vector<int>&A){
  if(aborted)return;if(limit&&nodes>=limit){aborted=true;return;}++nodes;
  int f=1;while(f<=M&&A[f]<=K)++f;
  if(f>M){++accepted;string key;int area=0;for(int v:A){key.push_back((char)v);area+=v;}profiles.insert(key);
   if(area<minArea){minArea=area;witness=path;reverse(witness.begin(),witness.end());}
  }
  int lo=top==1?3:top+4,hi=min(2*f-1,2*M-3);
  for(int q=hi;q>=lo;q-=2){
   vector<int>B(M+1);int r=q/2;for(int e=0;e<=M;e++){int d=(e+r)/q;B[e]=d+A[abs(e-q*d)];}
   path.push_back(q);visit(q,B);path.pop_back();if(aborted)return;
  }
 }
 void run(){vector<int>A(M+1);iota(A.begin(),A.end(),0);visit(1,A);
  cout<<"{\"M\":"<<M<<",\"K\":"<<K<<",\"nodes\":"<<nodes<<",\"accepted\":"<<accepted<<",\"unique_normal_profiles\":"<<profiles.size()<<",\"min_area\":"<<minArea<<",\"complete\":"<<(aborted?"false":"true")<<",\"word\":[";
  for(size_t i=0;i<witness.size();i++){if(i)cout<<",";cout<<witness[i];}cout<<"]}\n";
 }
};
int main(int argc,char**argv){if(argc<3)return 2;int M=atoi(argv[1]),K=atoi(argv[2]);uint64_t lim=argc>3?strtoull(argv[3],nullptr,10):0;Search(M,K,lim).run();}
