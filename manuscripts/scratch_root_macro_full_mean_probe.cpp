// New diagnostic only. Exact random WORD mean on full top macro colors.
// No registered file or bound is written. Integer sum over ALL color words.
#include <algorithm>
#include <array>
#include <iostream>
#include <numeric>
#include <random>
#include <vector>
using namespace std;
long long factorial(int h){long long z=1;for(int i=2;i<=h;++i)z*=i;return z;}
long long cost_sum(const vector<int>& x,int h){
 vector<int> order(h);iota(order.begin(),order.end(),0);long long total=0;
 do{auto a=x;for(int d:order)for(int i=0;i<h-d;++i)
   if(a[i]>a[h+d+i]){swap(a[i],a[h+d+i]);++total;}
 }while(next_permutation(order.begin(),order.end()));
 return total;
}
int main(int argc,char**argv){
 int h=argc>1?stoi(argv[1]):4;bool exhaustive=argc>2&&string(argv[2])=="all";
 int tries=argc>3?stoi(argv[3]):1000;
 vector<int>x(2*h);iota(x.begin(),x.end(),0);vector<int> best=x;
 long long mx=-1,count=0;mt19937 rng(543+h);
 if(exhaustive){do{auto c=cost_sum(x,h);++count;if(c>mx){mx=c;best=x;}}
 while(next_permutation(x.begin(),x.end()));}
 else{for(int trial=0;trial<tries;++trial){
  if(trial%20==0)shuffle(x.begin(),x.end(),rng);
  else{x=best;swap(x[rng()%x.size()],x[rng()%x.size()]);}
  auto c=cost_sum(x,h);++count;if(c>mx){mx=c;best=x;}
 }}
 cout<<"{\"h\":"<<h<<",\"exhaustive\":"<<(exhaustive?"true":"false")
     <<",\"inputs\":"<<count<<",\"maxNumerator\":"<<mx<<",\"denominator\":"<<factorial(h)
     <<",\"input\":[";
 for(int i=0;i<2*h;++i){if(i)cout<<",";cout<<best[i];}cout<<"]}"<<endl;
}
