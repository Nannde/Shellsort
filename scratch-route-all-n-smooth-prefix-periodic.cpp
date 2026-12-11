#include <algorithm>
#include <cassert>
#include <cmath>
#include <iostream>
#include <numeric>
#include <random>
#include <vector>
using ll=long long;

struct Result{double rho,square,maxfee;};
Result simulate(std::vector<ll>v,const std::vector<ll>&word){
 int q=int(v.size());ll W=0;double square=0,maxfee=0;
 std::vector<ll>out(q);std::vector<unsigned char>used(q);
 for(ll g:word){out=v;std::fill(used.begin(),used.end(),0);ll fee=0;
  for(int r=0;r<q;r++){
   int s=int((r+g)%q);ll turn=(r+g)/q,right=v[s]+1LL*q*turn;
   if(v[r]>right){assert(!used[r]&&!used[s]);used[r]=used[s]=1;
    out[r]=right;out[s]=v[r]-1LL*q*turn;fee++;
   }
  }
  v.swap(out);W+=fee;double f=double(fee)/q;square+=f*f;maxfee=std::max(maxfee,f);
 }
 return {double(W)/q,square,maxfee};
}

int main(int argc,char**argv){
 int stop=argc>1?std::stoi(argv[1]):18,trials=argc>2?std::stoi(argv[2]):20;
 std::mt19937_64 rng(2026101719);
 for(int k=4;k<=stop;k++){
  int q=1<<k;ll c=1LL*q*(q-1);std::vector<ll>word;
  for(ll p2=1;p2<c;p2*=2)for(ll g=p2;g<c;g*=3)
   if(g>=q&&g/q<g%q)word.push_back(g);
  std::sort(word.rbegin(),word.rend());
  std::vector<ll>canonical(q);for(int r=0;r<q;r++)canonical[r]=-1LL*(q-1)*r;
  Result first=simulate(canonical,word),best=first,bestsq=first;
  for(int trial=0;trial<trials;trial++){
   std::vector<int>z(q,0);int support=2+rng()%std::min(q-1,50);std::vector<int>sites;
   for(int t=0;t<support;t++)sites.push_back(rng()%q);
   for(int t=0;t<=q;t++)z[sites[rng()%sites.size()]]++;
   std::vector<ll>a(q,0);for(int r=1;r<q;r++)a[r]=a[r-1]+1-z[r];
   ll lo=*std::min_element(a.begin(),a.end());for(ll&x:a)x-=lo;
   std::vector<int>indegree(q),avail,phase(q);for(int r=0;r<q;r++){indegree[r]=(z[r]==0);if(!indegree[r])avail.push_back(r);}
   for(int rank=0;rank<q;rank++){
    assert(!avail.empty());int j=rng()%avail.size(),r=avail[j];avail[j]=avail.back();avail.pop_back();phase[r]=rank;
    int next=(r+1)%q;if(z[next]==0){assert(indegree[next]==1);indegree[next]=0;avail.push_back(next);}
   }
   std::vector<ll>v(q);for(int r=0;r<q;r++)v[r]=phase[r]-q*a[r];
   for(int r=0;r<q;r++)assert(v[(r+1)%q]+1LL*q*(1+(r==q-1))>v[r]);
   Result actual=simulate(v,word);if(actual.rho>best.rho)best=actual;if(actual.square>bestsq.square)bestsq=actual;
  }
  double lq=std::log(double(q));
  std::cout<<"q="<<q<<" passes="<<word.size()<<" canonicalrho="<<first.rho
   <<" /ln="<<first.rho/lq<<" /ln1.5="<<first.rho/std::pow(lq,1.5)
   <<" canonicalsq="<<first.square<<" /ln="<<first.square/lq
   <<" best_rho="<<best.rho<<" best_sq="<<bestsq.square<<" best_sq/ln="<<bestsq.square/lq
   <<" maxfee="<<bestsq.maxfee<<std::endl;
 }
}
