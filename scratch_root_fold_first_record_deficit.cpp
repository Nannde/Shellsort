#include <algorithm>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
struct Search{
 int J,K,best=-1;long long nodes=0,records=0;vector<int>path,word,profile;
 Search(int j,int k):J(j),K(k){}
 void visit(int q,const vector<int>&e,const vector<int>&c){
  ++nodes;for(int i=1;i<=J;i++){int budget=i==J?K:K-1,need=e[i]==0?0:(e[i]%2?1:2);if(c[i]+need>budget)return;}
  vector<int>A(J+1);bool ok=true;int area=0;
  for(int i=1;i<=J;i++){A[i]=e[i]+c[i];area+=A[i];if(A[i]>(i==J?K:K-1))ok=false;}
  if(ok&&A[J]==K){++records;int d=K*J-area;if(d>best){best=d;word=path;word.push_back(1);profile=A;}}
  if(q<3)return;auto E=e,C=c;for(int i=1;i<=J;i++){int d=(E[i]+q/2)/q;C[i]+=d;E[i]=abs(E[i]-q*d);}
  path.push_back(q);visit(q-2,E,C);path.pop_back();visit(q-2,e,c);
 }
 void list(const vector<int>&v){cout<<"[";for(size_t i=0;i<v.size();i++){if(i)cout<<",";cout<<v[i];}cout<<"]";}
 void run(){vector<int>e(J+1),c(J+1);iota(e.begin(),e.end(),0);visit(2*J-1,e,c);
  cout<<"{\"k\":"<<K<<",\"j\":"<<J<<",\"complete\":true,\"nodes\":"<<nodes<<",\"record_paths\":"<<records<<",\"max_deficit\":"<<best<<",\"word\":";list(word);cout<<",\"profile\":";list(profile);cout<<"}\n";
 }
};
int main(int argc,char**argv){if(argc!=3)return 2;int K=atoi(argv[1]),lim=atoi(argv[2]);for(int j=K;j<=lim;j+=2)Search(j,K).run();}
