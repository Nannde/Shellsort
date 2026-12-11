#include <algorithm>
#include <cmath>
#include <iostream>
#include <vector>

int fee(int e,const std::vector<int>& w){
 int a=0;
 for(int q:w){int z=(e+(q-1)/2)/q;a+=z;e=std::abs(e-q*z);}
 return a;
}
int main(){
 const int R=1000,H=18;
 double best=4/std::log(5.0);
 for(int t=1;t<=3;t++){
  std::vector<int> cap(H+1,0);std::vector<std::vector<int>> words(H+1);
  for(int q=1;q<2*R;q+=2){
   for(int p=1;p<q || (t==1&&p==1);p+=2){
    if(t==1&&q>1)break;
    if(t==2&&p>1)break;
    std::vector<int>w;
    if(t==3)w={q,p,1}; else if(t==2)w={q,1};else w={1};
    int peak=0;
    for(int e=1;e<=R;e++){
     int f=fee(e,w);peak=std::max(peak,f);
     if(peak>H)break;
     for(int h=peak;h<=H;h++)if(e>cap[h]){cap[h]=e;words[h]=w;}
    }
    if(t<3)break;
   }
   if(t==1)break;
  }
  for(int h=1;h<=H;h++)if(cap[h]>0&&cap[h]<R){
   double rate=(h+2.0*t)/std::log(2.0*cap[h]+1);
   if(rate<best+0.02){std::cout<<"t="<<t<<" h="<<h<<" R="<<cap[h]<<" rate="<<rate<<" word=";for(int q:words[h])std::cout<<q<<",";std::cout<<"\n";}
   if(rate<best-1e-9)best=rate;
  }
 }
 std::cout<<"best="<<best<<"\n";
}
