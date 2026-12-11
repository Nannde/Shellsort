#include <algorithm>
#include <cassert>
#include <cmath>
#include <iomanip>
#include <iostream>
#include <numeric>
#include <random>
#include <vector>
using ll=long long;
long double bank(const std::vector<ll>&v,int h=1){
 int q=v.size();std::vector<ll>a(q),z(q),w(q);std::vector<int>pos(q,-1);
 auto f=[h](ll x)->long double{assert(x>=0);return x?(long double)x/h*std::log((long double)x/h):0;};
 for(int r=0;r<q;r++){
  a[r]=(-v[r]+q-1)/q;if(-v[r]+q-1<0)a[r]=-v[r]/q;
  int s=int((v[r]%q+q)%q);assert(pos[s]<0);pos[s]=r;
 }
 z[0]=2+a[q-1]-a[0];for(int r=1;r<q;r++)z[r]=1+a[r-1]-a[r];
 assert(std::accumulate(z.begin(),z.end(),0LL)==q+1);
 ll cur=0;for(int j=0;j<h;j++)cur+=z[(q-j)%q];w[0]=cur;
 for(int r=1;r<q;r++){cur+=z[r]-z[(r-h+q)%q];w[r]=cur;}
 long double now=0,total=0;for(ll x:w)now+=f(x);
 for(int u=0;u<q;u++){
  total+=now;int r=pos[u],s=(r+h)%q;
  now-=f(w[r])+f(w[s]);--w[r];++w[s];now+=f(w[r])+f(w[s]);
 }
 return total/((long double)q*q);
}
bool held(const std::vector<ll>&v,ll g){int q=v.size();for(int r=0;r<q;r++)if(v[r]>=v[(r+g)%q]+q*((r+g)/q))return false;return true;}
int main(int argc,char**argv){
 int top=argc>1?std::stoi(argv[1]):12,trials=argc>2?std::stoi(argv[2]):100;
 std::mt19937_64 rng(202610171733ULL);
 for(int k=3;k<=top;k++){
  int q=1<<k;ll c=1LL*q*(q-1);std::vector<ll>gaps;
  for(ll p=1;p<c;p*=2)for(ll g=p;g<c;g*=3)if(g>=q&&g/q<g%q)gaps.push_back(g);
  std::sort(gaps.rbegin(),gaps.rend());
  long double worst=0,maxrho=0,maxsq=0,maxfinal=0,maxcolrho=0,maxcolsq=0;int worsttrial=-1;
  for(int trial=0;trial<trials;trial++){
   std::vector<ll>v(q),out(q),a(q),z(q);std::vector<char>used(q);
   if(trial==0)z[0]=q;
   else if(trial<=8){
    int period=(trial==8?q:1<<std::min(k,trial));
    for(int r=0;r<q;r++)z[r]=(r%period<period/2)?0:2;
   }
   else{
    int piles=2+rng()%std::min(q-1,1+trial%32);std::vector<int>sites(piles);
    for(int&i:sites)i=rng()%q;
    for(int j=0;j<q;j++)++z[sites[rng()%piles]];
   }
   for(int r=1;r<q;r++)a[r]=a[r-1]+1-z[r];
   for(int r=0;r<q;r++)v[r]=r-q*a[r];
   assert(held(v,q)&&held(v,q+1));
   long double initial=bank(v),rho=0,sq=0;std::vector<long double>colrho(k),colsq(k);
   for(ll g:gaps){
    assert(held(v,2*g)&&held(v,3*g));out=v;std::fill(used.begin(),used.end(),0);ll fee=0;
    for(int r=0;r<q;r++){int s=(r+g)%q;ll turn=(r+g)/q,right=v[s]+q*turn;
     if(v[r]>right){assert(!used[r]&&!used[s]);used[r]=used[s]=1;out[r]=right;out[s]=v[r]-q*turn;++fee;}}
    v.swap(out);long double f=(long double)fee/q;rho+=f;sq+=f*f;
    int valuation=0;for(ll gg=g;gg%2==0;gg/=2)++valuation;
    assert(valuation<k);colrho[valuation]+=f;colsq[valuation]+=f*f;
   }
   long double ratio=sq/initial;
   if(trial<=8)std::cout<<"structured q="<<q<<" trial="<<trial<<" B="<<double(initial)<<" rho="<<double(rho)<<" sq="<<double(sq)<<" ratio="<<double(ratio)<<std::endl;
   if(ratio>worst){worst=ratio;worsttrial=trial;}
   maxrho=std::max(maxrho,rho);maxsq=std::max(maxsq,sq);maxfinal=std::max(maxfinal,bank(v));
   maxcolrho=std::max(maxcolrho,*std::max_element(colrho.begin(),colrho.end()));
   maxcolsq=std::max(maxcolsq,*std::max_element(colsq.begin(),colsq.end()));
  }
  std::cout<<std::setprecision(12)<<"q="<<q<<" trials="<<trials<<" P="<<gaps.size()<<" maxrho="<<double(maxrho)<<" maxsq="<<double(maxsq)<<" max_square_over_initialB="<<double(worst)<<" at_trial="<<worsttrial<<" max_finalB="<<double(maxfinal)<<" max_column_rho="<<double(maxcolrho)<<" max_column_square="<<double(maxcolsq)<<std::endl;
 }
}
