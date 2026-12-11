// UNREGISTERED diagnostic: independently uniform INPUT and full WORD.
#include <algorithm>
#include <iostream>
#include <numeric>
#include <random>
#include <vector>
int main(){
 std::mt19937 rng(443);
 for(int H:{16,32,64,128,256,512,1024,2048}){
  long long total[3]={0,0,0};int reps=200;
  std::vector<int>x(2*H),w(H);
  for(int k=0;k<reps;k++){
   std::iota(x.begin(),x.end(),0);std::shuffle(x.begin(),x.end(),rng);
   for(int type=0;type<3;type++){
    auto a=x;std::iota(w.begin(),w.end(),0);
    if(type==1)std::reverse(w.begin(),w.end());
    if(type==2)std::shuffle(w.begin(),w.end(),rng);
    for(int d:w)for(int i=0;i<H-d;i++)
     if(a[i]>a[H+i+d]){std::swap(a[i],a[H+i+d]);total[type]++;}
   }
  }
  std::cout<<H;
  for(auto c:total)std::cout<<" "<<(double)c/(reps*H);
  std::cout<<std::endl;
 }
}
