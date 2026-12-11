#include <algorithm>
#include <cassert>
#include <cmath>
#include <iostream>
#include <numeric>
#include <random>
#include <tuple>
#include <vector>
using ll=long long;
struct Simulator{
 int q;std::vector<ll>word;
 explicit Simulator(int qq,double theta):q(qq){
  ll c=1LL*q*(q-1);
  std::vector<std::tuple<double,ll>>weighted;
  for(ll p2=1,a=0;p2<c;p2*=2,a++)for(ll g=p2,b=0;g<c;g*=3,b++)
   if(g>=q&&g/q<g%q)weighted.emplace_back(a+theta*b,g);
  std::sort(weighted.rbegin(),weighted.rend());for(auto [v,g]:weighted)word.push_back(g);
 }
 int run(const std::vector<int>&z,bool verbose=false){
  std::vector<ll>a(q,0),e(q),u(q),out(q);int r=0,fee=0;assert(z[0]>0);
  for(int s=1;s<q;s++)a[s]=a[s-1]+1-z[s];
  ll lo=*std::min_element(a.begin(),a.end());for(ll&x:a)x-=lo;
  assert(2+a[q-1]-a[0]==z[0]);
  for(ll g:word){
   ll t=g/q;int s=g%q;
   for(int v=0;v<q;v++){e[v]=a[v]-a[(v-s+q)%q]-t-(v<s);u[v]=std::max(0LL,e[v]);}
   bool left=e[r]>=0,right=e[(r+s)%q]>0;assert(!(left&&right));
   ll pile=1+a[(r-1+q)%q]-a[r]+(r==0);assert(pile>=1);
   int oldr=r;r=(r-s*left+s*right+q)%q;fee+=left;
   for(int v=0;v<q;v++)out[v]=a[v]-u[v]+u[(v+s)%q];a.swap(out);
   ll after=1+a[(r-1+q)%q]-a[r]+(r==0);assert(after>=1);
   if(verbose&&(left||right))std::cout<<"  g="<<g<<" from="<<oldr<<" to="<<r
    <<" direction="<<(left?'L':'R')<<" pile="<<pile<<" after="<<after<<std::endl;
  }
  return fee;
 }
};
int main(int argc,char**argv){
 int q=argc>1?std::stoi(argv[1]):256,steps=argc>2?std::stoi(argv[2]):100000;
 double theta=argc>3?std::stod(argv[3]):std::log2(3.);
 Simulator sim(q,theta);std::mt19937_64 rng(2026101711+q);std::vector<int>bestz(q);int best=-1;
 for(int restart=0;restart<5;restart++){
  std::vector<int>z(q,0);z[0]=1;
  int support=3+rng()%std::min(q-2,30);std::vector<int>sites={0};
  for(int t=1;t<support;t++)sites.push_back(rng()%q);
  for(int t=0;t<q;t++)z[sites[rng()%sites.size()]]++;
  int value=sim.run(z);
  for(int tt=0;tt<steps;tt++){
   int a=rng()%q,b=rng()%q;if(a==b||z[a]<1+(a==0))continue;
   int cap=z[a]-(a==0);int amount=(rng()%4==0)?1+rng()%cap:1;
   z[a]-=amount;z[b]+=amount;int next=sim.run(z);
   double temperature=.15+.7*(1-double(tt)/steps);
   if(next>=value||std::generate_canonical<double,53>(rng)<std::exp((next-value)/temperature))value=next;
   else {z[a]+=amount;z[b]-=amount;}
   if(value>best){best=value;bestz=z;
    std::cout<<"q="<<q<<" restart="<<restart<<" step="<<tt<<" best="<<best<<" passes="<<sim.word.size()<<std::endl;
   }
  }
 }
 std::cout<<"BEST q="<<q<<" moves="<<best<<" nonzero:";
 for(int r=0;r<q;r++)if(bestz[r])std::cout<<" "<<r<<":"<<bestz[r];std::cout<<std::endl;
 assert(sim.run(bestz,true)==best);
}
