// Unregistered diagnostic: fixed halfrotation, independent EDGE vs diagonal COLOR.
#include <algorithm>
#include <iostream>
#include <numeric>
#include <random>
#include <vector>
int main(){
 std::mt19937 rng(444);
 for(int H:{8,16,32,64,128,256,512,1024}){
  std::vector<std::pair<int,int>> edges;
  for(int i=0;i<H;i++)for(int j=i;j<H;j++)edges.push_back({i,j});
  std::vector<int> w(H);long long total[2]={0,0};int reps=200;
  for(int k=0;k<reps;k++)for(int type=0;type<2;type++){
   std::vector<int>a(2*H);for(int i=0;i<H;i++){a[i]=H+i;a[H+i]=i;}
   if(type==0){
    std::shuffle(edges.begin(),edges.end(),rng);
    for(auto [i,j]:edges)if(a[i]>a[H+j]){std::swap(a[i],a[H+j]);total[type]++;}
   }else{
    std::iota(w.begin(),w.end(),0);std::shuffle(w.begin(),w.end(),rng);
    for(int d:w)for(int i=0;i<H-d;i++)if(a[i]>a[H+i+d]){std::swap(a[i],a[H+i+d]);total[type]++;}
   }
  }
  std::cout<<H<<" "<<(double)total[0]/(reps*H)<<" "<<(double)total[1]/(reps*H)<<std::endl;
 }
}
