#include <algorithm>
#include <cassert>
#include <cmath>
#include <iostream>
#include <queue>
#include <vector>
using ll=long long;
int main(){for(int q:{128,256,512,1024,2048,4096}){
 int cap=q*(q-1),epoch=1;while(epoch<cap)epoch*=2;
 double L=std::pow(std::log(double(q)),0.25);
 int R=std::max(2,int(std::ceil(std::sqrt(double(epoch))/L)));
 std::vector<ll>w(q);for(int r=0;r<q;r++)w[r]=1LL*r*(q+1);
 auto member=[&](ll x){return x>=0&&x>=w[x%q];};
 std::vector<int>prev(cap+1,-1),next(cap+1,2*cap+1);std::vector<unsigned char>hole(cap+1,0);int last=-1;
 for(int h=1;h<cap;h++)if(!member(h)){hole[h]=1;prev[h]=last;if(last>=0)next[last]=h;last=h;}
 std::priority_queue<int>todo;
 auto radius=[&](int h){return std::min(h-prev[h],next[h]-h);};
 auto enqueue=[&](int h){if(h>0&&h<cap&&hole[h]&&radius(h)>=R&&member(2LL*h)&&member(3LL*h))todo.push(h);};
 auto rebuild=[&](){for(int h=1;h<cap;h++)if(hole[h])enqueue(h);};rebuild();
 int low=0,high=0,epochs=1;double highcost=0;ll c=cap,G=cap/2;
 auto adjoin=[&](ll gap){
  assert(!member(gap)&&member(2*gap)&&member(3*gap));int v=gap%q;auto old=w;
  for(int r=0;r<q;r++)w[r]=std::min(old[r],gap+old[(r-v+q)%q]);
  for(int r=0;r<q;r++)for(ll hx=w[r];hx<old[r];hx+=q){
   int h=hx;assert(h>0&&h<cap&&hole[h]);hole[h]=0;G--;
   int a=prev[h],b=next[h];if(a>=0)next[a]=b;if(b<cap)prev[b]=a;
   enqueue(a);enqueue(b);if(h%2==0)enqueue(h/2);if(h%3==0)enqueue(h/3);
  }
  c=*std::max_element(w.begin(),w.end())-q+1;
 };
 while(c>std::pow(double(q),1.35)&&low<10000){
  if(c<=epoch/2){while(c<=epoch/2)epoch/=2;R=std::max(2,int(std::ceil(std::sqrt(double(epoch))/L)));epochs++;rebuild();}
  bool did=false;
  while(!todo.empty()){
   int g=todo.top();todo.pop();if(!hole[g]||radius(g)<R||!member(2LL*g)||!member(3LL*g))continue;
   highcost+=1.0/radius(g);high++;adjoin(g);did=true;break;
  }
  if(did)continue;
  ll bg=0,bm=0,bc=c;
  for(int v=1;v<q;v++){
   ll lower=std::max((w[2*v%q]+1)/2,(w[3*v%q]+2)/3),g=v+std::max(0LL,(lower-v+q-1)/q)*q;
   if(g>=w[v]||g<bm)continue;ll gain=0,nc=0;
   for(int r=0;r<q;r++){ll nv=std::min(w[r],g+w[(r-v+q)%q]);gain+=w[r]-nv;nc=std::max(nc,nv);}
   gain/=q;nc=nc-q+1;if(gain>bm||(gain==bm&&nc<bc)){bg=g;bm=gain;bc=nc;}
  }
  assert(bg);low++;adjoin(bg);
 }
 double fee=low/2.0+highcost;
 std::cout<<"q="<<q<<" c="<<c<<" low="<<low<<" high="<<high<<" epochs="<<epochs<<" highfee="<<highcost<<" Wfee="<<fee<<" /ln="<<fee/std::log(double(q))<<" /ln2="<<fee/std::log(double(q))/std::log(double(q))<<std::endl;
}}
