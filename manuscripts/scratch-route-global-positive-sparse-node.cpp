#include <algorithm>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <string>
#include <tuple>
#include <vector>
using I=long long;
struct Row {std::vector<I>w,word;I childC=0;};
Row build(int d,I R,double A,int form,int mainJ,int policy){
  if(d==1)return {{0},{}};
  Row child=build(d/2,R,A,form,mainJ,policy),out;
  out.childC=*std::max_element(child.w.begin(),child.w.end())-d/2+1;
  out.w.resize(d);for(int r=0;r<d;r++)out.w[r]=r*R;
  auto add=[&](I g){assert(g<out.w[g%d]);assert(2*g>=out.w[2*g%d]&&3*g>=out.w[3*g%d]);std::vector<I>nw(d);for(int r=0;r<d;r++)nw[r]=std::min(out.w[r],g+out.w[(r-g%d+d)%d]);out.w.swap(nw);out.word.push_back(g);};
  for(I h:child.word)if(2*h<out.w[2*h%d])add(2*h);
  int J=std::lround(std::log2(d));
  int L=form==2?mainJ:J;
  int k=std::ceil(A*L/(form==1?std::log2(L+2)*std::log2(L+2):std::log2(L+2)));
  for(int step=0;step<k;step++){
    std::tuple<I,I,I,I> best={INT64_MAX,INT64_MAX,INT64_MAX,INT64_MAX};I bg=-1;
    for(int r=1;r<d;r+=2){
      I lo=std::max({(out.w[2*r%d]+1)/2,(out.w[3*r%d]+2)/3,I(r)});
      I g=r+d*std::max(I(0),(lo-r+d-1)/d);
      if(g>=out.w[r])continue;
      I m=0,s=0,em=0,es=0;for(int t=0;t<d;t++){I v=std::min(out.w[t],g+out.w[(t-r+d)%d]);m=std::max(m,v);s+=v;if(t%2==0)em=std::max(em,v),es+=v;}
      std::tuple<I,I,I,I> score=policy==0?std::make_tuple(m,s,I(0),g):policy==1?std::make_tuple(s,m,I(0),g):policy==2?std::make_tuple(em,m,s,g):policy==3?std::make_tuple(es,m,s,g):std::make_tuple(g,m,s,I(0));
      if(score<best)best=score,bg=g;
    }
    if(bg<0)break;add(bg);
  }
  return out;
}
int main(int argc,char**argv){
 int maxJ=argc>1?std::atoi(argv[1]):12;
 int minform=argc>2?std::atoi(argv[2]):0;
 double onlyA=argc>3?std::atof(argv[3]):-1;
 int minJ=argc>4?std::atoi(argv[4]):3;
 int policy=argc>6?std::atoi(argv[6]):0;
 for(int form=minform;form<3;form++)for(double A:{0.5,1.0,2.0,4.0})if(onlyA<0||onlyA==A)for(int J=minJ;J<=maxJ;J++){
   int q=1<<J;auto z=build(q,q+1,A,form,J,policy);I c=*std::max_element(z.w.begin(),z.w.end())-q+1;
   std::cout<<"form="<<form<<" policy="<<policy<<" A="<<A<<" J="<<J<<" passes="<<z.word.size()<<" c="<<c<<" exponent="<<std::log(double(c))/std::log(double(q));
   I em=0,om=-I(q+1),sumdiff=0;for(int r=0;r<q/2;r++){I ev=z.w[2*r]/2,od=(z.w[2*r+1]-(q+1))/2;em=std::max(em,ev);om=std::max(om,od);sumdiff+=ev-od;}
   I ce=em-q/2+1,co=om-q/2+1;
   assert(sumdiff%(q/2)==0&&sumdiff/(q/2)<=q+1);
   assert(c==std::max(2*ce-1,I(q+1)+2*co-1));
   std::cout<<" childC="<<z.childC<<" Ce="<<ce<<" Co="<<co<<" ray_excess="<<sumdiff/(q/2);
   if(argc>5&&std::string(argv[5])=="word"){std::cout<<" word=";for(auto g:z.word)std::cout<<g<<",";}
   std::cout<<"\n"<<std::flush;
 }
}
