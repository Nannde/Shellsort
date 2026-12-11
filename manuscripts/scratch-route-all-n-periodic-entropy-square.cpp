#include <algorithm>
#include <cassert>
#include <cmath>
#include <iomanip>
#include <iostream>
#include <numeric>
#include <vector>
using ll=long long;

// Exact affine-periodic states; only the evaluation of z log z is floating.
long double bank(const std::vector<ll>&v){
 int q=v.size();std::vector<ll>a(q),z(q);std::vector<int>pos(q,-1);
 auto f=[](ll x)->long double{assert(x>=0);return x?x*std::log((long double)x):0;};
 for(int r=0;r<q;r++){
  a[r]=(-v[r]+q-1)/q;if(-v[r]+q-1<0)a[r]=-(v[r])/q;
  int s=int((v[r]%q+q)%q);assert(pos[s]<0);pos[s]=r;
 }
 z[0]=2+a[q-1]-a[0];for(int r=1;r<q;r++)z[r]=1+a[r-1]-a[r];
 assert(std::accumulate(z.begin(),z.end(),0LL)==q+1);
 long double now=0,total=0;for(ll x:z)now+=f(x);
 for(int u=0;u<q;u++){
  total+=now;int r=pos[u],s=(r+1)%q;
  now-=f(z[r])+f(z[s]);--z[r];++z[s];now+=f(z[r])+f(z[s]);
 }
 return total/((long double)q*q);
}
bool held(const std::vector<ll>&v,ll g){int q=v.size();for(int r=0;r<q;r++)if(v[r]>=v[(r+g)%q]+q*((r+g)/q))return false;return true;}
int main(int argc,char**argv){
 int top=argc>1?std::stoi(argv[1]):18;
 long double theta=argc>2?std::stold(argv[2]):std::log(3.L)/std::log(2.L);
 for(int k=3;k<=top;k++){
  int q=1<<k;ll c=1LL*q*(q-1);
  struct Gap{ll g;int a,b;};std::vector<Gap>gaps;
  for(ll p=1,a=0;p<c;p*=2,a++)for(ll g=p,b=0;g<c;g*=3,b++)if(g>=q&&g/q<g%q)gaps.push_back({g,int(a),int(b)});
  std::sort(gaps.begin(),gaps.end(),[&](Gap x,Gap y){long double dx=x.a+theta*x.b,dy=y.a+theta*y.b;return std::abs(dx-dy)<1e-12?x.g>y.g:dx>dy;});
  std::vector<ll>v(q),out(q);for(int r=0;r<q;r++)v[r]=-1LL*(q-1)*r;
  long double initial=bank(v),before=initial,sq=0,rho=0,worst=0,mindrop=1e30L;ll worstg=0;int nonzero=0;
  std::vector<char>used(q);
  for(auto item:gaps){ll g=item.g;assert(held(v,2*g)&&held(v,3*g));out=v;std::fill(used.begin(),used.end(),0);ll fee=0;
   for(int r=0;r<q;r++){int s=(r+g)%q;ll turn=(r+g)/q,right=v[s]+q*turn;if(v[r]>right){assert(!used[r]&&!used[s]);used[r]=used[s]=1;out[r]=right;out[s]=v[r]-q*turn;++fee;}}
   v.swap(out);long double after=bank(v),delta=before-after,f=(long double)fee/q;
   assert(delta>-1e-11);if(fee){++nonzero;mindrop=std::min(mindrop,delta);long double ratio=f*f/delta;if(ratio>worst){worst=ratio;worstg=g;}}
   sq+=f*f;rho+=f;before=after;
  }
  std::cout<<std::setprecision(12)<<"q="<<q<<" theta="<<double(theta)<<" P="<<gaps.size()<<" active="<<nonzero<<" rho="<<double(rho)<<" square="<<double(sq)<<" bank="<<double(initial)<<" drop="<<double(initial-before)<<" maxratio="<<double(worst)<<" atg="<<worstg<<" mindrop="<<double(mindrop)<<std::endl;
 }
}
