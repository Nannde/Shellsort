#include <algorithm>
#include <cmath>
#include <iostream>
#include <vector>

int main(){for(int k=4;k<=18;k++){
 int h=1<<k;std::vector<int>gens;int p3=1;while(true){int p2=1;while(1LL*p2*p3<h)p2*=2;gens.push_back(p2*p3);if(p2==1)break;p3*=3;}
 int q=gens[0],T=0;for(int i=1;i<(int)gens.size();i++){int a=gens[i-1];while(a%2==0)a/=2;int d0=gens[i-1]&-gens[i-1],d1=gens[i]&-gens[i];T+=(d0/d1-1)*gens[i];}int n=T-q+1;
 std::vector<unsigned char>S(n+1,0);S[0]=1;for(int i=1;i<=n;i++)for(int g:gens)if(i>=g&&S[i-g]){S[i]=1;break;}
 int low=0;for(int i=0;i<n;i++)low+=!S[i];std::vector<int>x(n);int al=0,ah=low;for(int i=0;i<n;i++)x[i]=S[i]?ah++:al++;
 std::vector<int>word;for(int p2=1;p2<h;p2*=2)for(int v=p2;v<h;v*=3)word.push_back(v);std::sort(word.rbegin(),word.rend());
 long long W=0;for(int g:word)for(int i=g;i<n;i++){int j=i;while(j>=g&&x[j-g]>x[j]){std::swap(x[j-g],x[j]);W++;j-=g;}}
 if(!std::is_sorted(x.begin(),x.end()))return 1;
 std::cout<<"h="<<h<<" n="<<n<<" W="<<W<<" W/NlnN="<<W/n/std::log(n)<<" W/Nln2N="<<W/n/std::log(n)/std::log(n)<<std::endl;
}}
