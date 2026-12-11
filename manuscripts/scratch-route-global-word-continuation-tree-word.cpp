#include <algorithm>
#include <cassert>
#include <cmath>
#include <iostream>
#include <numeric>
#include <random>
#include <string>
#include <vector>
using ll=long long;
void med(const std::vector<ll>&a,int l,int r,std::vector<ll>&b){if(l>=r)return;int m=(l+r)/2;b.push_back(a[m]);med(a,l,m,b);med(a,m+1,r,b);}
ll tree_key(ll g,ll cap,bool bfs){ll lo=0,hi=cap,k=0,depth=0;while(true){ll mid=(lo+hi)/2;if(g==mid)break;if(g<mid){k++;hi=mid;}else{k+=mid-lo;lo=mid;}depth++;}return bfs?depth*cap+g:k;}
std::vector<ll> build(int q,std::string mode){std::vector<ll>w(q),word;for(int r=0;r<q;r++)w[r]=1LL*r*(q+1);ll c=1LL*q*(q-1),cap=1;while(cap<=c)cap*=2;std::vector<ll>priority(c);for(ll g=1;g<c;g++)priority[g]=tree_key(g,cap,mode=="bfs");
 while(c>std::pow(double(q),1.35)){ll best=0,bestkey=1LL<<62;
  for(ll g=1;g<c;g++)if(g<w[g%q]&&2*g>=w[(2*g)%q]&&3*g>=w[(3*g)%q]&&priority[g]<bestkey){best=g;bestkey=priority[g];}
  assert(best);auto t=w;for(int r=0;r<q;r++)t[r]=std::min(w[r],best+w[(r-best%q+q)%q]);w.swap(t);word.push_back(best);c=*std::max_element(w.begin(),w.end())-q+1;
 }if(q==32){for(auto g:word)std::cerr<<g<<",";std::cerr<<std::endl;}return word;}ll fee(std::vector<ll>v,const std::vector<ll>&word){int q=v.size();ll W=0;std::vector<ll>out(q);for(ll g:word){out=v;std::vector<bool>used(q);for(int r=0;r<q;r++){ll t=(r+g)/q;int s=(r+g)%q;ll right=v[s]+q*t;if(v[r]>right){assert(!used[r]&&!used[s]);used[r]=used[s]=true;out[r]=right;out[s]=v[r]-q*t;W++;}}v.swap(out);}return W;}
int main(int argc,char**argv){int top=argc>1?std::stoi(argv[1]):1024,trials=argc>2?std::stoi(argv[2]):30;std::mt19937 rng(20261017);
 for(int q=16;q<=top;q*=2){std::vector<std::vector<ll>>sources;std::vector<ll>v(q);for(int r=0;r<q;r++)v[r]=-1LL*(q-1)*r;sources.push_back(v);
  for(int tt=0;tt<trials;tt++){std::vector<int>z(q),sites(q);std::iota(sites.begin(),sites.end(),0);std::shuffle(sites.begin(),sites.end(),rng);int k=2+rng()%std::min(q-1,20);for(int i=0;i<q;i++)z[sites[rng()%k]]++;std::vector<int>a(q),sigma(q);for(int r=1;r<q;r++)a[r]=a[r-1]+1-z[r];std::iota(sigma.begin(),sigma.end(),0);for(int r=0;r<q;r++)v[r]=sigma[r]-1LL*q*a[r];sources.push_back(v);}
  for(std::string mode:{"preorder","bfs"}){auto word=build(q,mode);ll best=0,canon=fee(sources[0],word);for(auto x:sources)best=std::max(best,fee(x,word));std::cout<<"q="<<q<<" mode="<<mode<<" passes="<<word.size()<<" canonicalrho="<<double(canon)/q<<" sampledmaxrho="<<double(best)/q<<" /ln="<<double(best)/q/std::log(q)<<" /ln2="<<double(best)/q/std::log(q)/std::log(q)<<std::endl;}
 }
}



