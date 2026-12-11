// UNREGISTERED Monte Carlo discovery only, NEVER a bound or theorem.
#include <algorithm>
#include <iostream>
#include <numeric>
#include <random>
#include <vector>
int main(){std::mt19937 rng(461);for(int H:{16,36,64,128,256})for(int q=1;q<=H;q++)if(H%q==0){int t=H/q;std::vector<int>x(2*H),d(H);std::iota(d.begin(),d.end(),0);for(int i=0;i<2*H;i++)x[i]=2*t*(q-1-i%q)+i/q;
 long long sum=0;int high=0,trials=3000;for(int rep=0;rep<trials;rep++){auto a=x;std::shuffle(d.begin(),d.end(),rng);int w=0;for(int c:d)for(int i=0;i<H-c;i++)if(a[i]>a[H+i+c]){std::swap(a[i],a[H+i+c]);w++;}sum+=w;high=std::max(high,w);}
 std::cout<<"H "<<H<<" q "<<q<<" mean/H "<<double(sum)/(H*trials)<<" maximum "<<high<<std::endl;
}}
