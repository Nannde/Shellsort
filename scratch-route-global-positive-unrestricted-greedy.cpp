#include <algorithm>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <tuple>
#include <vector>
using I=long long;

int main(int argc,char**argv){
  int maxJ=argc>1?std::atoi(argv[1]):10;
  int policy=argc>2?std::atoi(argv[2]):0;
  double factor=argc>3?std::atof(argv[3]):1;
  for(int J=3;J<=maxJ;++J){
    int family=argc>5?std::atoi(argv[5]):0;
    int q=family==1?(1<<J)-1:family==2?(1<<J)+1:family==3?int(std::pow(3.0,J)+.5)-1:1<<J;
    I R=q+1;
    int budget=std::ceil(factor*J*J/std::log2(J+2));
    std::vector<I>w(q),word;
    std::vector<int>valuation(J*2+2);
    for(int r=0;r<q;++r)w[r]=r*R;
    int hit=-1;I depth=0;
    int profile=(argc>4)?std::atoi(argv[4]):0;
    for(int step=0;step<budget;++step){
      std::tuple<I,I,I>best={INT64_MAX,INT64_MAX,INT64_MAX};I bg=-1;
      I currentC=*std::max_element(w.begin(),w.end())-q+1;
      I threshold=std::max(I(1),currentC/(policy==3?2:4));
      for(int r=1;r<q;++r){
        I lo=std::max({(w[2*r%q]+1)/2,(w[3*r%q]+2)/3,I(r)});
        I g=r+I(q)*std::max(I(0),(lo-r+q-1)/q);
        if(g>=w[r])continue;
        I mx=0,sum=0,soft=0;
        for(int s=0;s<q;++s){
          I z=std::min(w[s],g+w[(s-r+q)%q]);
          mx=std::max(mx,z);sum+=z;
          soft+=std::max(I(0),threshold-z);
        }
        I valuation=0;for(I a=g;a%2==0;a/=2)++valuation;
        I mix=std::gcd(I(q),g);
        auto score=policy==0?std::make_tuple(mx,sum,g):
                   policy==1?std::make_tuple(sum,mx,g):
                   policy==2?std::make_tuple(g,mx,sum):
                   policy==5?std::make_tuple(mix,g,sum):std::make_tuple(-soft,sum,g);
        if(score<best)best=score,bg=g;
      }
      if(bg<0)break;
      I beforeC=*std::max_element(w.begin(),w.end())-q+1;
      depth=std::max(depth,(beforeC+bg-1)/bg);
      assert(bg<w[bg%q]&&2*bg>=w[2*bg%q]&&3*bg>=w[3*bg%q]);
      auto old=w;
      for(int r=0;r<q;++r)w[r]=std::min(old[r],bg+old[(r-bg%q+q)%q]);
      word.push_back(bg);int v=0;for(I g=bg;g%2==0;g/=2)++v;++valuation[v];
      I c=*std::max_element(w.begin(),w.end())-q+1;
      if(profile&&J==maxJ){
        I sum=0;for(I z:w)sum+=z;
        std::cout<<"PROFILE step="<<step+1<<" beforeC="<<beforeC<<" g="<<bg
          <<" afterC="<<c<<" sum="<<sum<<" low=[";
        for(int a=1;a<=16;a*=2){int n=0;for(I z:w)n+=z<=c/a;std::cout<<(a==1?"":",")<<n;}
        std::cout<<"]\n";
      }
      if(hit<0&&std::log(double(std::max(c,I(1))))/std::log(double(q))<std::sqrt(2.0))hit=step+1;
    }
    I c=*std::max_element(w.begin(),w.end())-q+1;
    std::cout<<"J="<<J<<" q="<<q<<" policy="<<policy<<" budget="<<budget
      <<" paid="<<word.size()<<" c="<<c<<" a="<<std::log(double(std::max(c,I(1))))/std::log(double(q))
      <<" first_below_sqrt2="<<hit<<" conductor_relative_depth="<<depth<<" valuation=[";
    for(int v=0;v<int(valuation.size());++v)if(valuation[v])std::cout<<v<<":"<<valuation[v]<<",";
    std::cout<<"] word=[";for(int i=0;i<int(word.size());++i)std::cout<<(i?",":"")<<word[i];
    std::cout<<"]\n"<<std::flush;
  }
}
