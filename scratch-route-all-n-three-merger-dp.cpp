#include <algorithm>
#include <array>
#include <cmath>
#include <iostream>
#include <vector>

int edge(int n,std::array<int,3>a,int r,const std::vector<int>&word){
 std::vector<unsigned char> low(n,0),next(n);for(int s=0;s<3;s++)for(int k=0;k<a[s];k++)low[s+3*k]=1;
 int marker=r+3*a[r],fee=0;
 for(int g:word){
  int before=0,all=0;
  for(int j=marker%g;j<n;j+=g)if(low[j]){all++;if(j<marker)before++;}
  fee+=marker/g-before;int newmarker=marker%g+g*all;
  std::fill(next.begin(),next.end(),0);
  for(int s=0;s<std::min(g,n);s++){int count=0;for(int j=s;j<n;j+=g)count+=low[j];for(int k=0;k<count;k++)next[s+g*k]=1;}
  low.swap(next);marker=newmarker;
 }
 return fee;
}
int main(){
 for(int n: {9,12,18,24,36,48,72,96,144,192}){
  std::array<int,3>L;for(int r=0;r<3;r++)L[r]=(n+2-r)/3;
  std::vector<int>w;for(int g=1;g<n;g*=2)w.push_back(g);std::reverse(w.begin(),w.end());
  int b1=L[1]+1,b2=L[2]+1;auto index=[&](auto a){return (a[0]*b1+a[1])*b2+a[2];};
  std::vector<int>dp((L[0]+1)*b1*b2,-1000000);dp[0]=0;
  for(int a0=0;a0<=L[0];a0++)for(int a1=0;a1<=L[1];a1++)for(int a2=0;a2<=L[2];a2++){
   std::array<int,3>a={a0,a1,a2};int value=dp[index(a)];
   for(int r=0;r<3;r++)if(a[r]<L[r]){auto b=a;b[r]++;dp[index(b)]=std::max(dp[index(b)],value+edge(n,a,r,w));}
  }
  int maximum=dp.back();std::cout<<"n="<<n<<" p="<<w.size()<<" maximum="<<maximum<<" W/Np="<<double(maximum)/n/w.size()<<" W/Nln="<<double(maximum)/n/std::log(n)<<std::endl;
 }
}
