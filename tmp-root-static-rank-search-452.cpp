// UNREGISTERED diagnostics. Exact ALL color words for each sampled graph/state.
// No universal inequality follows from this search.
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <random>
#include <vector>
using namespace std;
struct Edge {int i,j,c;};
int main(){
 mt19937 gen(452); long long total=0; double best=0; ofstream out("tmp-root-static-rank-search-452-output.txt");
 for(int C: {4,5,6,7}){
  int rounds=C<=5?12000:C==6?5000:1200;
  for(int trial=0;trial<rounds;trial++){
   int P=3+gen()%6,Q=P;vector<Edge>E;bool used[10][10]={};
   for(int c=0;c<C;c++){
    vector<int>p(Q);iota(p.begin(),p.end(),0);shuffle(p.begin(),p.end(),gen);
    for(int i=0;i<P;i++)if(!used[i][p[i]] && gen()%100<70){used[i][p[i]]=1;E.push_back({i,P+p[i],c});}
   }
   vector<int>x(P+Q);for(auto &v:x)v=(gen()%2)*2;int z=gen()%(P+Q);x[z]=1;
   vector<int>w(C);iota(w.begin(),w.end(),0);vector<long long>mu(E.size());long long num=0,recourse=0;
   do{
    auto a=x;num++;total++;
    for(int c:w)for(int e=0;e<(int)E.size();e++){auto [i,j,cc]=E[e];if(c==cc && a[i]>a[j]){
     int d=(a[i]==1)-(a[j]==1);mu[e]+=d;recourse+=abs(d);swap(a[i],a[j]);
    }}
   }while(next_permutation(w.begin(),w.end()));
   long long square=0;for(auto v:mu)square+=v*v;
   double S=(double)square/(num*num);
   if(S>best+1e-12){
    best=S;
    out<<"S="<<square<<"/"<<num*num<<" recourse="<<recourse<<"/"<<num<<" P="<<P<<" C="<<C<<" x=";
    for(auto v:x)out<<v<<",";out<<" edges=";for(auto [i,j,c]:E)out<<"("<<i<<","<<j<<","<<c<<")";out<<endl;
    cout<<"C="<<C<<" trial="<<trial<<" max="<<S<<" histories="<<total<<endl;
   }
   if(square>num*num){cout<<"COUNTEREXAMPLE exact"<<endl;return 0;}
  }
  cout<<"completed C="<<C<<" rounds="<<rounds<<" histories="<<total<<endl;
 }
}
