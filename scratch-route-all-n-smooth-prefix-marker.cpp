#include <algorithm>
#include <cassert>
#include <cmath>
#include <iostream>
#include <numeric>
#include <random>
#include <vector>
using ll=long long;
int main(int argc,char**argv){
 std::mt19937_64 rng(2026101707);
 for(int k=3;k<=13;k++){
  int q=1<<k;ll c=1LL*q*(q-1);std::vector<ll>word;
  for(ll p2=1;p2<c;p2*=2)for(ll g=p2;g<c;g*=3)
   if(g>=q && g/q<g%q)word.push_back(g);
  std::sort(word.rbegin(),word.rend());
  int trials=argc>1?std::stoi(argv[1]):150,best=0;ll totalbest=0;
  for(int tt=0;tt<trials;tt++){
   std::vector<ll>z(q,0),a(q,0);std::vector<int>res,fees;
   if(tt<4)z[(tt*q/4)%q]=q+1;
   else {int support=2+rng()%std::min(q-1,24);std::vector<int>sites;
    for(int t=0;t<support;t++)sites.push_back(rng()%q);
    for(int t=0;t<=q;t++)z[sites[rng()%sites.size()]]++;
   }
   for(int r=1;r<q;r++)a[r]=a[r-1]+1-z[r];
   ll lo=*std::min_element(a.begin(),a.end());for(ll&x:a)x-=lo;
   assert(2+a[q-1]-a[0]==z[0]);
   for(int r=0;r<q;r++)if(z[r]){res.push_back(r);fees.push_back(0);}
   for(ll g:word){
    ll t=g/q;int s=g%q;std::vector<ll>e(q),u(q),out(q);
    for(int r=0;r<q;r++){
     int v=(r-s+q)%q;e[r]=a[r]-a[v]-t-(r<s);u[r]=std::max(0LL,e[r]);
    }
    for(size_t j=0;j<res.size();j++){
     int r=res[j];bool left=e[r]>=0,right=e[(r+s)%q]>0;
     assert(!(left&&right));fees[j]+=left;
     res[j]=(r-s*left+s*right+q)%q;
    }
    for(int r=0;r<q;r++)out[r]=a[r]-u[r]+u[(r+s)%q];a.swap(out);
    lo=*std::min_element(a.begin(),a.end());for(ll&x:a)x-=lo;
    for(int r=0;r<q;r++)assert(1+a[(r-1+q)%q]-a[r]+(r==0)>=0);
   }
   int mx=*std::max_element(fees.begin(),fees.end());
   if(mx>best){best=mx;totalbest=std::accumulate(fees.begin(),fees.end(),0LL);}
  }
  double lnq=std::log(double(q));
  std::cout<<"q="<<q<<" passes="<<word.size()<<" max_marker="<<best
    <<" /ln="<<best/lnq<<" /ln2="<<best/lnq/lnq
    <<" trial_total="<<totalbest<<" trials="<<trials<<std::endl;
 }
}
