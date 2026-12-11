#include <algorithm>
#include <cassert>
#include <cmath>
#include <functional>
#include <iostream>
#include <numeric>
#include <queue>
#include <random>
#include <vector>
using ll=long long;
void median(const std::vector<ll>&in,int lo,int hi,std::vector<ll>&out){if(lo>=hi)return;int m=(lo+hi)/2;out.push_back(in[m]);median(in,lo,m,out);median(in,m+1,hi,out);}
int main(int argc,char**argv){
 int top=argc>1?std::stoi(argv[1]):12;
 int mode=argc>2?std::stoi(argv[2]):0;
 for(int B=1;B<=top;B++){
  ll p4=1,p3=1;for(int i=0;i<B;i++){p4*=4;p3*=3;}
  int q=int(2*p3);std::vector<ll>word;
  for(ll g=p4,j=0;j<=B;j++,g=g/4*3)word.push_back(g);
  std::vector<ll>gens;for(ll g:word)gens.push_back(2*g);gens.push_back(3*p3);
  if(mode==1)std::reverse(word.begin(),word.end());
  if(mode==2){auto old=word;word.clear();median(old,0,int(old.size()),word);}
  if(mode==3){std::mt19937_64 rng(20261017+B);std::shuffle(word.begin(),word.end(),rng);}
  std::vector<ll>w(q,1LL<<60);w[0]=0;
  using Item=std::pair<ll,int>;std::priority_queue<Item,std::vector<Item>,std::greater<Item>>heap;heap.push({0,0});
  while(!heap.empty()){
   auto [x,r]=heap.top();heap.pop();if(w[r]!=x)continue;
   for(ll g:gens){int s=(r+g)%q;if(w[s]>x+g){w[s]=x+g;heap.push({x+g,s});}}
  }
  std::vector<int>order(q),phase(q);std::iota(order.begin(),order.end(),0);
  std::sort(order.begin(),order.end(),[&](int r,int s){return w[r]<w[s];});
  for(int j=0;j<q;j++)phase[order[j]]=j;
  std::vector<ll>v(q),out(q);std::vector<unsigned char>used(q);ll genus=0;
  for(int r=0;r<q;r++){ll a=(w[r]-r)/q;genus+=a;v[r]=phase[r]-q*a;}
  ll W=0;double square=0;
  for(ll g:word){out=v;std::fill(used.begin(),used.end(),0);ll fee=0;
   for(int r=0;r<q;r++){
    int s=int((r+g)%q);ll turn=(r+g)/q,right=v[s]+1LL*q*turn;
    if(v[r]>right){assert(!used[r]&&!used[s]);used[r]=used[s]=1;out[r]=right;out[s]=v[r]-1LL*q*turn;fee++;}
   }
   v.swap(out);W+=fee;double f=double(fee)/q;square+=f*f;
  }
  std::cout<<"B="<<B<<" q="<<q<<" c="<<*std::max_element(w.begin(),w.end())-q+1
    <<" rho="<<double(W)/q<<" rho/B="<<double(W)/q/B<<" square="<<square<<std::endl;
 }
}
