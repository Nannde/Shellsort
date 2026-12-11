#include <algorithm>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <string>
#include <vector>
using namespace std;
int power3(int h){int v=1;while(h--)v*=3;return v;}
struct Search{
 int M,K,max_active=0;uint64_t limit,nodes=0,pruned=0,profiles=0,gates=0;bool aborted=false,found=false;vector<int>path,word,A,max_by_height;string kind;int hbad=0,jbad=-1;
 Search(int m,int k,uint64_t l):M(m),K(k),limit(l),max_by_height(k+1,0){}
 bool fail(string s,const vector<int>&a,int H,int j){found=true;kind=s;A=a;hbad=H;jbad=j;word=path;word.push_back(1);return true;}
 bool check(const vector<int>&edge,const vector<int>&paid){
  vector<int>a(M+1);int H=0,T=0;for(int i=0;i<=M;i++){a[i]=edge[i]+paid[i];H=max(H,a[i]);}if(H>K)return false;
  ++profiles;max_active=max(max_active,(int)path.size()+1);max_by_height[H]=max(max_by_height[H],(int)path.size()+1);for(int i=0;i<=M;i++)if(a[i]==H)T=i;int cap=(power3(H)-1)/2;
  if(2*M-T>cap)return fail("lastmax",a,H,-1);
  if(2*M+power3(H-a[M])>power3(H))return fail("endpoint",a,H,-1);
  for(int j=1;j<=M;j++){
   int S=*max_element(a.begin()+j,a.end());if(S>=H)continue;++gates;
   if(S==H-1){int V=j;while(a[V]!=H-1)++V;if(2*M+1-2*j+V>cap)return fail("suffix_H_minus_1",a,H,j);}
   else if(4*M+2-2*j-T>cap)return fail("suffix_lower",a,H,j);
  }
  return false;
 }
 bool visit(int q,const vector<int>&edge,const vector<int>&paid){
  if(aborted)return false;if(limit&&nodes>=limit){aborted=true;return false;}++nodes;
  int radius=0;for(int e=1;e<=M;e++){int need=edge[e]==0?0:(edge[e]%2?1:2);if(paid[e]+need>K){++pruned;return false;}radius=max(radius,edge[e]);}
  if(check(edge,paid))return true;if(q<3)return false;
  if(q>=2*radius+1)return visit(q-2,edge,paid);
  auto next=edge,cost=paid;int r=q/2;for(int e=1;e<=M;e++){int d=(next[e]+r)/q;cost[e]+=d;next[e]=abs(next[e]-q*d);}
  path.push_back(q);if(visit(q-2,next,cost))return true;path.pop_back();return visit(q-2,edge,paid);
 }
 void run(){vector<int>edge(M+1),paid(M+1);iota(edge.begin(),edge.end(),0);visit(2*M-1,edge,paid);
  cout<<"{\"L\":"<<M<<",\"K\":"<<K<<",\"nodes\":"<<nodes<<",\"profiles\":"<<profiles<<",\"max_active\":"<<max_active<<",\"gates\":"<<gates<<",\"complete\":"<<(aborted?"false":"true")<<",\"counterexample\":"<<(found?"true":"false")<<",\"kind\":\""<<kind<<"\",\"H\":"<<hbad<<",\"j\":"<<jbad<<",\"word\":[";
  for(size_t i=0;i<word.size();i++){if(i)cout<<",";cout<<word[i];}cout<<"],\"profile\":[";for(size_t i=0;i<A.size();i++){if(i)cout<<",";cout<<A[i];}cout<<"],\"max_by_height\":[";for(size_t i=0;i<max_by_height.size();i++){if(i)cout<<",";cout<<max_by_height[i];}cout<<"]}\n";
 }
};
int main(int argc,char**argv){if(argc<3)return 2;int lim=atoi(argv[1]),K=atoi(argv[2]);uint64_t budget=argc>3?strtoull(argv[3],nullptr,10):0;for(int L=1;L<=lim;L++){Search s(L,K,budget);s.run();if(s.found||s.aborted)break;}}
