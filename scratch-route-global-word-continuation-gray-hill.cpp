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
std::vector<ll> build(int q,std::string mode){std::vector<ll>w(q),word;for(int r=0;r<q;r++)w[r]=1LL*r*(q+1);ll c=1LL*q*(q-1);
 while(c>std::pow(double(q),1.35)) {ll H=(c+1)/2;std::vector<ll>b,out;for(ll g=H;g<H+q;g++)if(g<w[g%q])b.push_back(g);
  if(mode=="resbit"||mode=="resmedian"){out=b;std::vector<int>pri(q);if(mode=="resbit"){for(int r=0;r<q;r++){int x=r,t=0;for(int h=1;h<q;h*=2){t=t*2+(x&1);x/=2;}pri[r]=t;}}else{std::vector<ll>rr(q),oo;std::iota(rr.begin(),rr.end(),0);med(rr,0,q,oo);for(int i=0;i<q;i++)pri[oo[i]]=i;}std::sort(out.begin(),out.end(),[&](ll x,ll y){return pri[x%q]<pri[y%q];});}else if(mode=="median")med(b,0,b.size(),out);else if(mode=="desc")out=std::vector<ll>(b.rbegin(),b.rend());else if(mode=="asc")out=b;else {int cap=1;while(cap<int(b.size()))cap*=2;for(int i=0;i<cap;i++){int x=(mode=="gray"?(i^(i>>1)):i),r=0;for(int t=1;t<cap;t*=2){r=2*r+(x&1);x/=2;}if(r<int(b.size()))out.push_back(b[r]);}}
  for(ll g:out){assert(2*g>=w[(2*g)%q]&&3*g>=w[(3*g)%q]);auto t=w;for(int r=0;r<q;r++)t[r]=std::min(w[r],g+w[(r-g%q+q)%q]);w.swap(t);word.push_back(g);}
  ll nc=*std::max_element(w.begin(),w.end())-q+1;assert(nc<=H);c=nc;
 }return word;}
ll fee(std::vector<ll>v,const std::vector<ll>&word){int q=v.size();ll W=0;std::vector<ll>out(q);for(ll g:word){out=v;std::vector<bool>used(q);for(int r=0;r<q;r++){ll t=(r+g)/q;int s=(r+g)%q;ll right=v[s]+q*t;if(v[r]>right){assert(!used[r]&&!used[s]);used[r]=used[s]=true;out[r]=right;out[s]=v[r]-q*t;W++;}}v.swap(out);}return W;}
int marked(std::vector<int> z,const std::vector<ll>&word){int q=z.size();std::vector<ll>a(q),e(q),u(q),out(q);for(int r=1;r<q;r++)a[r]=a[r-1]+1-z[r];std::vector<int>pos,fees;for(int r=0;r<q;r++)if(z[r]){pos.push_back(r);fees.push_back(0);}for(ll g:word){int s=g%q;ll t=g/q;for(int r=0;r<q;r++){e[r]=a[r]-a[(r-s+q)%q]-t-(r<s);u[r]=std::max(0LL,e[r]);}for(int j=0;j<int(pos.size());j++){int r=pos[j];bool left=e[r]>=0,right=e[(r+s)%q]>0;assert(!(left&&right));fees[j]+=left;pos[j]=(r-s*left+s*right+q)%q;}for(int r=0;r<q;r++)out[r]=a[r]-u[r]+u[(r+s)%q];a.swap(out);}return *std::max_element(fees.begin(),fees.end());}
int main(int argc,char**argv){int q=argc>1?std::stoi(argv[1]):256,T=argc>2?std::stoi(argv[2]):10000;std::mt19937 rng(2026101789);auto w=build(q,"gray");int best=0;std::vector<int>witness;for(int rep=0;rep<5;rep++){std::vector<int>z(q);for(int j=0,m=1;m<q;j++,m*=2)z[(rep%2? q-m:m)%q]+=m;z[0]+=2;int cur=marked(z,w);for(int t=0;t<T;t++){int i=rng()%q,j=rng()%q;if(!z[i])continue;z[i]--;z[j]++;int f=marked(z,w);double temp=std::max(.05,1.2*(1.-double(t)/T));if(f>=cur||std::generate_canonical<double,32>(rng)<std::exp((f-cur)/temp))cur=f;else{z[i]++;z[j]--;}if(cur>best){best=cur;witness=z;std::cout<<"q="<<q<<" restart="<<rep<<" trial="<<t<<" bestmarker="<<best<<std::endl;}}}std::cout<<"witness=";for(int r=0;r<q;r++)if(witness[r])std::cout<<r<<":"<<witness[r]<<",";std::cout<<std::endl;}
