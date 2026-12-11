#include <algorithm>
#include <cmath>
#include <iostream>
#include <vector>
using ll=long long;
int main(){for(int q:{128,256,512,1024,2048,4096,8192}){
 std::vector<ll>w(q);for(int r=0;r<q;r++)w[r]=1LL*r*(q+1);
 ll c=1LL*q*(q-1),G=c/2;int steps=0;double smallest=1;
 std::vector<ll>word;
 while(c>std::pow(double(q),1.35)&&steps<10000){
  ll bg=0,bm=0,bc=c;int bv=0;
  for(int v=1;v<q;v++){
   ll lower=std::max((w[2*v%q]+1)/2,(w[3*v%q]+2)/3);
   ll g=v+std::max(0LL,(lower-v+q-1)/q)*q;
   if(g>=w[v]||g<bm)continue;
   ll gain=0,nc=0;
   for(int r=0;r<q;r++){
    ll nv=std::min(w[r],g+w[(r-v+q)%q]);gain+=w[r]-nv;nc=std::max(nc,nv);
   }
   gain/=q;nc=nc-q+1;
   if(gain>bm||(gain==bm&&nc<bc)){bg=g;bm=gain;bc=nc;bv=v;}
  }
  if(!bg)break;
  smallest=std::min(smallest,double(bm)/G);
  auto next=w;for(int r=0;r<q;r++)next[r]=std::min(w[r],bg+w[(r-bv+q)%q]);w.swap(next);
  G-=bm;c=bc;steps++;word.push_back(bg);
 }
 std::cout<<"q="<<q<<" c="<<c<<" steps="<<steps<<" Wfee="<<steps/2.0<<" fee/ln="<<steps/2.0/std::log(double(q))<<" fee/ln2="<<steps/2.0/std::log(double(q))/std::log(double(q))<<" minfraction="<<smallest<<" word=";
 for(int i=0;i<std::min(12,int(word.size()));i++)std::cout<<word[i]<<",";std::cout<<std::endl;
}}
