#include <algorithm>
#include <cmath>
#include <iostream>
#include <numeric>
#include <random>
#include <vector>

std::vector<int> gaps(int n){std::vector<int>g;for(long long a=1;a<n;a*=2)for(long long b=a;b<n;b*=3)g.push_back((int)b);std::sort(g.rbegin(),g.rend());return g;}
long long run(std::vector<int>a,const std::vector<int>&g,std::vector<long long>*cols=nullptr){long long w=0;for(int h:g){long long wh=0;for(int i=h;i<(int)a.size();i++){if(a[i-h]>a[i]){std::swap(a[i-h],a[i]);wh++;}}w+=wh;if(cols){int c=0;for(int z=h;z%2==0;z/=2)c++;(*cols)[c]+=wh;}}if(!std::is_sorted(a.begin(),a.end())){std::cerr<<"bad matching simulation\n";std::exit(1);}return w;}
int reversebits(int x,int k){int y=0;while(k--){y=2*y+x%2;x/=2;}return y;}
int main(int argc,char**argv){
 std::mt19937_64 gen(85310);
 for(int k=17;k<=22;k++){
  int n=1<<k;auto g=gaps(n);std::vector<int>x(n);std::iota(x.begin(),x.end(),0);std::reverse(x.begin(),x.end());
  auto wr=run(x,g);for(int i=0;i<n;i++)x[i]=reversebits(i,k);auto wb=run(x,g);std::shuffle(x.begin(),x.end(),gen);auto wu=run(x,g);
  long long best=std::max({wr,wb,wu});std::vector<int> bx=x;
  if(k<=10){long long cur=wu;double temp=1.5;int limit=2000000/(k-2);for(int t=0;t<limit;t++){
   int i=gen()%n,j=gen()%n;std::swap(x[i],x[j]);long long nw=run(x,g);if(nw>=cur || std::generate_canonical<double,53>(gen)<std::exp((nw-cur)/temp)){cur=nw;if(cur>best){best=cur;bx=x;}}else std::swap(x[i],x[j]);
   temp=std::max(.15,1.5*(1-double(t)/limit));
  }}
  std::vector<long long>cols(k);run(bx,g,&cols);
  std::cout<<"k="<<k<<" p="<<g.size()<<" reverse="<<wr<<" bitreverse="<<wb<<" random="<<wu<<" best="<<best<<" W/Nk="<<double(best)/n/k<<" W/Nk2="<<double(best)/n/k/k<<" cols=";for(auto z:cols)std::cout<<z<<",";std::cout<<"\n";
 }
}
