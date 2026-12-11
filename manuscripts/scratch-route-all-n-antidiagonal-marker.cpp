#include <algorithm>
#include <cassert>
#include <cmath>
#include <iostream>
#include <numeric>
#include <random>
#include <vector>
using ll=long long;
int main(int argc,char**argv){
 int top=argc>1?std::stoi(argv[1]):6,trials=argc>2?std::stoi(argv[2]):100;
 std::mt19937_64 rng(2026101721);
 for(int B=1;B<=top;B++){
  ll p4=1,p3=1;for(int i=0;i<B;i++){p4*=4;p3*=3;}
  int q=int(2*p3);std::vector<ll>word;for(ll g=p4,j=0;j<=B;j++,g=g/4*3)word.push_back(g);
  std::vector<ll>gens;for(ll g:word)gens.push_back(2*g);gens.push_back(3*p3);
  // Independent shortest-path Apéry computation.
  std::vector<ll>w(q,1LL<<60);w[0]=0;
  for(int it=0;it<q;it++){
   bool changed=false;
   for(int r=0;r<q;r++)for(ll g:gens){int s=(r+g)%q;if(w[s]>w[r]+g){w[s]=w[r]+g;changed=true;}}
   if(!changed)break;
  }
  ll c=*std::max_element(w.begin(),w.end())-q+1;
  int best=0;std::vector<ll>bestfees;
  for(int tt=0;tt<trials;tt++){
   // Random genuine ideal: use min of translated semigroup rays.
   std::vector<ll>boundary=w;
   if(tt){int roots=1+rng()%std::min(q,20);
    for(int j=0;j<roots;j++){
     int r=rng()%q;ll shift=(rng()%(c/q+2))*q+r;
     for(int s=0;s<q;s++)boundary[s]=std::min(boundary[s],shift+w[(s-r+q)%q]);
    }
   }
   std::vector<ll>a(q);for(int r=0;r<q;r++){assert(boundary[r]%q==r);a[r]=(boundary[r]-r)/q;}
   std::vector<int>res;std::vector<ll>fees;
   for(int r=0;r<q;r++){
    auto aug=a;aug[r]++;bool legal=true;
    for(ll g:gens)for(int s=0;s<q;s++)if(aug[s]>aug[(s-g%q+q)%q]+(g+((s-g%q+q)%q)-s)/q){legal=false;break;}
    if(legal){res.push_back(r);fees.push_back(0);}
   }
   for(ll g:word){ll t=g/q;int s=g%q;std::vector<ll>e(q),u(q),out(q);
    for(int r=0;r<q;r++){e[r]=a[r]-a[(r-s+q)%q]-t-(r<s);u[r]=std::max(0LL,e[r]);}
    for(size_t j=0;j<res.size();j++){int r=res[j];bool left=e[r]>=0,right=e[(r+s)%q]>0;
     assert(!(left&&right));fees[j]+=left;res[j]=(r-s*left+s*right+q)%q;
    }
    for(int r=0;r<q;r++)out[r]=a[r]-u[r]+u[(r+s)%q];a.swap(out);
   }
   if(!fees.empty()&&*std::max_element(fees.begin(),fees.end())>best){best=*std::max_element(fees.begin(),fees.end());bestfees=fees;}
  }
  std::cout<<"B="<<B<<" q="<<q<<" c="<<c<<" passes="<<word.size()<<" maxmarker="<<best<<std::endl;
 }
}
