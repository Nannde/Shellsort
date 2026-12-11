#include <algorithm>
#include <cassert>
#include <cmath>
#include <iostream>
#include <numeric>
#include <random>
#include <string>
#include <vector>

void median(std::vector<int>& out, int lo, int hi) {
  if(lo >= hi) return;
  int m=(lo+hi)/2;
  out.push_back(m); median(out,lo,m); median(out,m+1,hi);
}
std::vector<int> word(int n, std::string mode) {
  int cap=1; while(cap<n) cap*=2;
  std::vector<int> w;
  for(int h=cap/2;h;h/=2) {
    if(mode=="median") median(w,h,std::min(2*h,n));
    else {
      int bits=0; while((1<<bits)<h) bits++;
      for(int i=0;i<h;i++) {
        int x=i,r=0;
        for(int b=0;b<bits;b++){r=2*r+(x&1);x>>=1;}
        if(h+r<n) w.push_back(h+r);
      }
    }
  }
  return w;
}
int fee(const std::vector<int>& x, const std::vector<int>& w) {
  auto a=x; int W=0;
  for(int g:w) for(int j=g;j<int(a.size());j++) {
    if(a[j-g]>a[j]){std::swap(a[j-g],a[j]);W++;}
  }
  assert(std::is_sorted(a.begin(),a.end()));
  return W;
}
int main(int argc,char**argv) {
  int top=argc>1?std::stoi(argv[1]):256;
  int trials=argc>2?std::stoi(argv[2]):30000;
  std::mt19937 rng(256147);
  for(int n=16;n<=top;n*=2) for(std::string mode:{"median","bitreverse"}) {
    auto w=word(n,mode); std::vector<int>x(n);std::iota(x.begin(),x.end(),0);
    int best=-1; std::vector<int>witness;
    for(int restart=0;restart<8;restart++) {
      std::shuffle(x.begin(),x.end(),rng); int cur=fee(x,w);
      for(int t=0;t<trials;t++) {
        int i=rng()%n,j=rng()%n;std::swap(x[i],x[j]);int f=fee(x,w);
        double temp=std::max(.05,2.0*(1.0-double(t)/trials));
        if(f>=cur||std::generate_canonical<double,32>(rng)<std::exp((f-cur)/temp))cur=f;
        else std::swap(x[i],x[j]);
        if(cur>best){best=cur;witness=x;}
      }
    }
    std::cout<<"n="<<n<<" mode="<<mode<<" iterations="<<8*trials
             <<" max_found="<<best<<" /Nlog="<<double(best)/n/std::log2(n)
             <<" /Nlog2="<<double(best)/n/std::pow(std::log2(n),2)
             <<" scope=sampled_actual_same_input_history_no_bound"<<std::endl;
  }
}
