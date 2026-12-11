#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <vector>
#include <string>
#include <unordered_set>
using namespace std;
struct Search{
 int J,K,best=-1;uint64_t limit,nodes=0,accepted=0;bool aborted=false;
 vector<int>path{1},word,profile;unordered_set<string>visited;uint64_t memo_hits=0;
 Search(int j,int k,uint64_t l):J(j),K(k),limit(l){}
 void visit(int top,const vector<int>&A){
  if(aborted)return;if(limit&&nodes>=limit){aborted=true;return;}++nodes;
  int f=1;while(f<=J&&A[f]<=(f==J?K:K-1))++f;
  if(f>J&&A[J]==K){++accepted;int area=accumulate(A.begin(),A.end(),0),D=K*J-area;
   if(D>best){best=D;word=path;reverse(word.begin(),word.end());profile=A;}
  }
  string key(reinterpret_cast<const char*>(&top),sizeof(top));for(int e=0;e<=top/2;e++){assert(A[e]>=0&&A[e]<=K&&K<256);key.push_back(static_cast<char>(A[e]));}
  if(visited.count(key)){++memo_hits;return;}visited.insert(move(key));
  int lo=top==1?3:top+4,hi=min(2*f-1,2*J-1);
  for(int q=hi;q>=lo;q-=2){
   vector<int>B(J+1);int r=q/2;for(int e=0;e<=J;e++){int d=(e+r)/q;B[e]=d+A[abs(e-q*d)];}
   path.push_back(q);visit(q,B);path.pop_back();if(aborted)return;
  }
 }
 void list(const vector<int>&v){cout<<"[";for(size_t i=0;i<v.size();i++){if(i)cout<<",";cout<<v[i];}cout<<"]";}
 void run(){vector<int>A(J+1);iota(A.begin(),A.end(),0);visit(1,A);
  cout<<"{\"k\":"<<K<<",\"j\":"<<J<<",\"nodes\":"<<nodes<<",\"accepted\":"<<accepted<<",\"memo_hits\":"<<memo_hits<<",\"unique_states\":"<<visited.size()<<",\"complete\":"<<(aborted?"false":"true")<<",\"max_deficit\":"<<best<<",\"word\":";list(word);cout<<",\"profile\":";list(profile);cout<<"}\n";
 }
};
int main(int argc,char**argv){if(argc<3)return 2;int K=atoi(argv[1]),lim=atoi(argv[2]);uint64_t budget=argc>3?strtoull(argv[3],nullptr,10):0;for(int j=K;j<=lim;j+=2){Search s(j,K,budget);s.run();if(s.aborted)break;}}
