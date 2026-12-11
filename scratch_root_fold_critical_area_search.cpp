#include <algorithm>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <string>
#include <unordered_set>
#include <vector>
using namespace std;
struct Search{
 int M,K,bestArea=1000000000,bestValue=1000000000;long long nodes=0,profiles=0;
 vector<int> path,areaWord,valueWord;unordered_set<string>seen;
 Search(int m,int k):M(m),K(k){}
 void assess(const vector<int>&e,const vector<int>&c){
  vector<int>A(M+1);int H=0,S=0;string key;
  for(int i=0;i<=M;i++){A[i]=e[i]+c[i];H=max(H,A[i]);S+=A[i];key.push_back((char)A[i]);}
  if(H>K)return;++profiles;seen.insert(key);
  if(S<bestArea){bestArea=S;areaWord=path;areaWord.push_back(1);}
  if(M==40){int sum=0,v=0;for(int i=1;i<=100;i++){int d=(i+40)/81;int a=d+A[abs(i-81*d)];sum+=a;v=max(v,sum+(100-i)*a);}
   if(v<bestValue){bestValue=v;valueWord={81};valueWord.insert(valueWord.end(),path.begin(),path.end());valueWord.push_back(1);}
  }
 }
 void visit(int q,const vector<int>&e,const vector<int>&c){
  ++nodes;for(int i=1;i<=M;i++){int need=e[i]==0?0:(e[i]%2?1:2);if(c[i]+need>K)return;}
  assess(e,c);if(q<3)return;
  auto E=e,C=c;for(int i=1;i<=M;i++){int d=(E[i]+q/2)/q;C[i]+=d;E[i]=abs(E[i]-q*d);}
  path.push_back(q);visit(q-2,E,C);path.pop_back();visit(q-2,e,c);
 }
 void list(const vector<int>&v){cout<<"[";for(size_t i=0;i<v.size();i++){if(i)cout<<",";cout<<v[i];}cout<<"]";}
 void run(){vector<int>e(M+1),c(M+1);iota(e.begin(),e.end(),0);visit(2*M-1,e,c);
  cout<<"{\"M\":"<<M<<",\"K\":"<<K<<",\"complete\":true,\"nodes\":"<<nodes<<",\"profiles\":"<<profiles<<",\"unique_profiles\":"<<seen.size()<<",\"min_area\":"<<bestArea<<",\"area_word\":";list(areaWord);
  cout<<",\"extension_m100\":"<<bestValue<<",\"extension_word\":";list(valueWord);cout<<"}\n";
 }
};
int main(int argc,char**argv){if(argc!=3)return 2;Search(atoi(argv[1]),atoi(argv[2])).run();}
