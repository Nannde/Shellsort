// Exploratory lower witnesses for explicitly supplied parent-ready words.
// The program never labels hill-climb outputs as worst-case upper bounds.
#include <algorithm>
#include <cassert>
#include <cmath>
#include <iostream>
#include <numeric>
#include <random>
#include <vector>
using namespace std;
long long fee(const vector<int>& x,const vector<int>& w){
 vector<int>a=x;long long z=0;
 for(int g:w){
  // Parent acquisition makes all entry inversions disjoint.
  int prev=-g-1;
  vector<int> p;
  for(int i=0;i+g<(int)a.size();++i)if(a[i]>a[i+g])p.push_back(i);
  vector<char> used(a.size(),0);
  for(int i:p){assert(!used[i]&&!used[i+g]);used[i]=used[i+g]=1;swap(a[i],a[i+g]);}
  z+=p.size();
 }
 assert(is_sorted(a.begin(),a.end()));return z;
}
int main(){
 int n,p,it,seed;
 while(cin>>n>>p>>it>>seed){
  vector<int>w(p),x(n),bestx;for(int&g:w)cin>>g;
  mt19937 rng(seed);long long best=-1,cur;
  vector<long long> calibrations;
  for(int source=0;source<6;++source){
   iota(x.begin(),x.end(),0);
   if(source==0)reverse(x.begin(),x.end());
   if(source==1)rotate(x.begin(),x.begin()+n/2,x.end());
   if(source==2){for(int i=0;i<n;++i)x[i]=(i%2?n/2-1-i/2:n-1-i/2);}
   if(source==3){int bits=0;while((1<<bits)<n)++bits;for(int i=0;i<n;++i){int r=0;for(int b=0;b<bits;++b)r=2*r+((i>>b)&1);x[i]=n-1-r;}}
   if(source>=4)shuffle(x.begin(),x.end(),rng);
   cur=fee(x,w);calibrations.push_back(cur);
   if(cur>best){best=cur;bestx=x;}
   for(int t=0;t<it;++t){
    int i=rng()%n,j=rng()%n;swap(x[i],x[j]);long long z=fee(x,w);
    if(z>=cur || (rng()%1000==0)){cur=z;}else swap(x[i],x[j]);
    if(cur>best){best=cur;bestx=x;}
    if(t%1000==999){x=bestx;cur=best;}
   }
  }
  cout<<"{\"n\":"<<n<<",\"passes\":"<<p<<",\"seed\":"<<seed<<",\"iterations_per_start\":"<<it<<",\"found_lower\":"<<best<<",\"source_fees\":[";
  for(size_t i=0;i<calibrations.size();++i)cout<<(i?",":"")<<calibrations[i];
  cout<<"],\"witness\":[";for(int i=0;i<n;++i)cout<<(i?",":"")<<bestx[i];cout<<"]}"<<endl;
 }
}
