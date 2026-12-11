#include <algorithm>
#include <cmath>
#include <iostream>
#include <vector>
int main(){for(int k: {8,12,16,18,20}){
 int h=1<<k;std::vector<int>gens;int p3=1;
 while(true){int p2=1;while(1LL*p2*p3<h)p2*=2;gens.push_back(p2*p3);if(p2==1)break;p3*=3;}
 int q=gens[0],T=0;for(int i=1;i<(int)gens.size();i++)T+=((gens[i-1]&-gens[i-1])/(gens[i]&-gens[i])-1)*gens[i];int n=T-q+1;
 std::vector<unsigned char>S(n+1,0);S[0]=1;for(int i=1;i<=n;i++)for(int g:gens)if(i>=g&&S[i-g]){S[i]=1;break;}
 int low=0;for(int i=0;i<n;i++)low+=!S[i];std::vector<int>x(n);int al=0,ah=low;for(int i=0;i<n;i++)x[i]=S[i]?ah++:al++;
 std::vector<int>word;for(int p2=1;p2<h;p2*=2)for(int v=p2;v<h;v*=3)word.push_back(v);std::sort(word.rbegin(),word.rend());
 long long fees[5]={0};int passes[5]={0};
 for(int g:word){long long fee=0;for(int i=g;i<n;i++){int j=i;while(j>=g&&x[j-g]>x[j]){std::swap(x[j-g],x[j]);fee++;j-=g;}}
  int band=std::min(4,int(5*std::log(double(g))/std::log(double(h))));fees[band]+=fee;passes[band]++;
 }
 std::cout<<"h="<<h<<" n="<<n;
 for(int b=0;b<5;b++)std::cout<<" band"<<b<<"="<<double(fees[b])/n/passes[b]<<"/"<<passes[b];
 std::cout<<std::endl;
}}
