#include <algorithm>
#include <chrono>
#include <cmath>
#include <iostream>
#include <numeric>
#include <random>
#include <vector>
using namespace std;
int score(vector<int> p,const vector<int>&g,int m){
 int w=0;for(int a:g)for(int i=0;i<m;++i){int j=m+(i+a)%m;if(p[i]>p[j])swap(p[i],p[j]),++w;}return w;
}
int main(int argc,char**argv){
 mt19937 rng(261018533);int seconds=argc>1?atoi(argv[1]):1;
 for(int m:{32,64,128,256,512}){
  int D=argc>2?m:ceil(log2(m));vector<int>support(m);iota(support.begin(),support.end(),0);shuffle(support.begin(),support.end(),rng);support.resize(D);
  for(int mode=0;mode<3;++mode){
   auto order=support;
   if(mode==1)sort(order.begin(),order.end());
   if(mode==2)sort(order.begin(),order.end(),[&](int a,int b){int ra=0,rb=0;for(int k=0;(1<<k)<m;++k)ra=2*ra+((a>>k)&1),rb=2*rb+((b>>k)&1);return ra<rb;});
   vector<int>p(2*m),bestp;int best=0;
   auto until=chrono::steady_clock::now()+chrono::seconds(seconds);
   while(chrono::steady_clock::now()<until){
    iota(p.begin(),p.end(),0);shuffle(p.begin(),p.end(),rng);int w=score(p,order,m);
    for(int t=0;t<100*m;++t){if(t%16==0&&chrono::steady_clock::now()>=until)break;int i=rng()%(2*m),j=rng()%(2*m);swap(p[i],p[j]);int z=score(p,order,m);if(z>=w||rng()%10000<10)w=z;else swap(p[i],p[j]);if(w>best)best=w,bestp=p;}
   }
   cout<<"m="<<m<<" D="<<D<<" mode="<<mode<<" maxfound="<<best<<" pervertex="<<double(best)/(2*m)<<" gatefraction="<<double(best)/(m*D)<<" support=[";for(int a:order)cout<<a<<",";cout<<"]\n"<<flush;
  }
 }
}
