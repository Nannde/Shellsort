#include <algorithm>
#include <cassert>
#include <cmath>
#include <iostream>
#include <numeric>
#include <vector>
using ll=long long;
int main(){for(int k:{4,6,8,10,12,14,16,18,20}){
 int h=1<<k,q=h;std::vector<std::pair<int,int>>digits;int olda=k,p3=1;
 while(olda){p3*=3;int a=0;while((1LL<<a)*p3<h)a++;digits.push_back({1<<(olda-a),(1<<a)*p3});olda=a;}
 std::vector<ll>w(q,-1),vals(1,0);for(auto [e,g]:digits){auto old=vals;vals.clear();for(ll x:old)for(int d=0;d<e;d++)vals.push_back(x+1LL*d*g);}
 for(ll x:vals){assert(w[x%q]<0);w[x%q]=x;}
 std::vector<int>order(q),phase(q);std::iota(order.begin(),order.end(),0);
 std::sort(order.begin(),order.end(),[&](int r,int s){return w[r]<w[s];});for(int j=0;j<q;j++)phase[order[j]]=j;
 std::vector<ll>v(q);ll genus=0;for(int r=0;r<q;r++){ll a=(w[r]-r)/q;genus+=a;v[r]=phase[r]-q*a;}
 std::vector<int>word;for(int p2=1;p2<h;p2*=2)for(int g=p2;g<h;g*=3)word.push_back(g);std::sort(word.rbegin(),word.rend());
 ll W=0;for(int g:word){auto out=v;std::vector<unsigned char>used(q,0);int fee=0;
  for(int r=0;r<q;r++){int s=(r+g)%q,turn=(r+g)/q;ll right=v[s]+1LL*q*turn;
   if(v[r]>right){assert(!used[r]&&!used[s]);used[r]=used[s]=1;out[r]=right;out[s]=v[r]-1LL*q*turn;fee++;}
  }v.swap(out);W+=fee;
 }
 for(int r=0;r<q;r++)assert(v[r]==r-genus);
 double rho=double(W)/q,logh=std::log(double(h));
 std::cout<<"h="<<h<<" Wper="<<W<<" rho="<<rho<<" /ln="<<rho/logh<<" /ln1.5="<<rho/std::pow(logh,1.5)<<" /ln2="<<rho/logh/logh<<std::endl;
}}
