#include <algorithm>
#include <cassert>
#include <cmath>
#include <iostream>
#include <numeric>
#include <tuple>
#include <vector>
using ll=long long;
struct Node{ll g;int a,b;double priority;};
int main(int argc,char**argv){
 int top=argc>1?std::stoi(argv[1]):18;
 for(int k=10;k<=top;k+=2){
  int q=1<<k,mask=q-1;ll c=1LL*q*(q-1);std::vector<Node>nodes;
  for(ll p2=1,a=0;p2<c;p2*=2,a++)for(ll g=p2,b=0;g<c;g*=3,b++)
   if(g>=q&&g/q<g%q)nodes.push_back({g,int(a),int(b),0});
  for(double theta:{.5,.75,1.,1.25,1.5,std::log2(3.),1.75,2.,3.}){
   auto order=nodes;for(auto&n:order)n.priority=n.a+theta*n.b;
   std::sort(order.begin(),order.end(),[](const Node&a,const Node&b){return a.priority!=b.priority?a.priority>b.priority:a.g>b.g;});
   std::vector<ll>w(q),v(q),out(q),wout(q);std::vector<unsigned char>used(q);
   for(int r=0;r<q;r++){w[r]=1LL*r*(q+1);v[r]=-1LL*(q-1)*r;}
   int passes=0,skip=0;ll W=0;double square=0,packing=0;std::vector<ll>word;
   auto held=[&](ll g){return g>=w[g&mask];};
   for(const auto&node:order){ll g=node.g;
    if(held(g)){skip++;continue;}
    assert(held(2*g)&&held(3*g));
    int radius=1;while(radius<g&&held(g-radius)&&held(g+radius))radius++;
    packing+=1./radius;passes++;word.push_back(g);
    out=v;std::fill(used.begin(),used.end(),0);ll fee=0;
    for(int r=0;r<q;r++){
     int s=int((r+g)&mask);ll turn=(r+g)>>k,right=v[s]+1LL*q*turn;
     if(v[r]>right){assert(!used[r]&&!used[s]);used[r]=used[s]=1;out[r]=right;out[s]=v[r]-1LL*q*turn;fee++;}
     wout[r]=std::min(w[r],g+w[(r-g)&mask]);
    }
    v.swap(out);w.swap(wout);W+=fee;double f=double(fee)/q;square+=f*f;
   }
   ll conductor=*std::max_element(w.begin(),w.end())-q+1;double lq=std::log(double(q));
   std::cout<<"q="<<q<<" theta="<<theta<<" passes="<<passes<<" skip="<<skip
    <<" conductor="<<conductor<<" paidpack="<<packing<<" paidpack/ln2="<<packing/lq/lq
    <<" actualrho="<<double(W)/q<<" actual/ln="<<double(W)/q/lq
    <<" sq/ln="<<square/lq<<std::endl;
  }
 }
}
