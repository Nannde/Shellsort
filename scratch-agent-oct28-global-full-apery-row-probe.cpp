#include <algorithm>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <limits>
#include <map>
#include <numeric>
#include <queue>
#include <utility>
#include <vector>

using I=std::int64_t;
using W=__int128_t;

I mod(W x,I m){I r=I(x%m);return r<0?r+m:r;}
I powmod(I b,int n,I m){I x=1;for(int i=0;i<n;++i)x=mod(W(x)*b,m);return x;}

struct State{std::vector<I> v,id;};
I runpass(State &s,I g){
  I H=s.v.size();
  auto mm=std::minmax_element(s.v.begin(),s.v.end());
  I maxell=(*mm.second-*mm.first)/g+1;
  std::vector<I> right(H),left(H);
  for(I ell=1;ell<=maxell;++ell){
    I shift=ell*g,rs=shift%H;
    for(I i=0;i<H;++i){I j=(i+rs)%H;
      if(s.v[i]>shift+s.v[j] ||
         (s.v[i]==shift+s.v[j] && s.id[i]>shift+s.id[j])){
        ++right[i];++left[j];
      }
    }
  }
  State out{std::vector<I>(H),std::vector<I>(H)};
  std::vector<bool> occupied(H);
  I count=0;
  for(I i=0;i<H;++i){
    I delta=g*(right[i]-left[i]),d=mod(W(i)+delta,H);
    assert(!occupied[d]);occupied[d]=true;
    out.v[d]=s.v[i]-delta;out.id[d]=s.id[i]-delta;
    count+=right[i];
  }
  assert(std::accumulate(out.v.begin(),out.v.end(),I(0))==
         std::accumulate(s.v.begin(),s.v.end(),I(0)));
  assert(std::accumulate(out.id.begin(),out.id.end(),I(0))==0);
  for(I i=0;i<H;++i){I j=(i+g)%H;
    assert(std::make_pair(out.v[i],out.id[i])<=
           std::make_pair(g+out.v[j],g+out.id[j]));
  }
  s=std::move(out);return count;
}

void one(int t,int m,std::ostream &out){
  int h=t*m;I B=I(1)<<t,H=I(1)<<h,lam=7-B;
  int depth=h+3;
  std::map<I,I> coinmap;
  for(int a=1;a<=depth;++a){
    I oldH=H*(I(1)<<a),oldc=powmod(lam,a,oldH);
    for(I d=1;d<H;d*=B){
      I gap=oldH+mod(W(oldc)*d,oldH),residue=gap%H;
      if(residue && (!coinmap.count(residue)||gap<coinmap[residue]))
        coinmap[residue]=gap;
    }
  }
  std::vector<std::pair<I,I>> coins(coinmap.begin(),coinmap.end());
  std::vector<I> A(H,std::numeric_limits<I>::max()/4);A[0]=0;
  using P=std::pair<I,I>;std::priority_queue<P,std::vector<P>,std::greater<P>> pq;
  pq.push({0,0});
  while(!pq.empty()){
    auto [price,r]=pq.top();pq.pop();if(price!=A[r])continue;
    for(auto [residue,gap]:coins){I rr=(r+residue)%H,dd=price+gap;
      if(dd<A[rr]){A[rr]=dd;pq.push({dd,rr});}
    }
  }
  I maxA=*std::max_element(A.begin(),A.end());
  assert(maxA < H*(I(1)<<(depth+1)));
  for(auto [residue,gap]:coins)for(I r=0;r<H;++r)
    assert(A[r]<=gap+A[mod(W(r)-residue,H)]);
  State state{std::vector<I>(H),std::vector<I>(H)};
  for(I i=0;i<H;++i)state.v[i]=A[(H-i)%H];
  assert(runpass(state,H)==0);
  std::vector<I> bydigit;
  I total=0;
  for(int j=m-1;j>=0;--j){
    I d=I(1)<<(j*t),g=H+d;
    I fee=runpass(state,g);bydigit.push_back(fee);total+=fee;
  }
  out<<"{\"B\":"<<B<<",\"m\":"<<m<<",\"H\":"<<H
     <<",\"old_depth\":"<<depth<<",\"distinct_old_residues\":"<<coins.size()
     <<",\"max_apery_over_H\":"<<double(maxA)/H
     <<",\"actual_moves_per_period\":"<<total
     <<",\"actual_moves_per_key\":"<<double(total)/H
     <<",\"per_digit_moves_per_key\":[";
  for(unsigned i=0;i<bydigit.size();++i){if(i)out<<',';out<<double(bydigit[i])/H;}
  out<<"],\"per_digit_moves_per_period\":[";
  for(unsigned i=0;i<bydigit.size();++i){if(i)out<<',';out<<bydigit[i];}
  out<<"]}";
  std::cout<<"B="<<B<<" m="<<m<<" H="<<H<<" W/key="<<double(total)/H<<" digits";
  for(I w:bydigit)std::cout<<' '<<double(w)/H;
  std::cout<<std::endl;
}

int main(){
  std::vector<std::pair<int,int>> cases;
  for(int t=3;t<=8;++t)for(int m=1;m<=7 && t*m<=21;++m)cases.push_back({t,m});
  std::ofstream out("scratch-agent-oct28-global-full-apery-row-probe-audit.json");
  out<<"{\"cases\":[";
  for(unsigned i=0;i<cases.size();++i){if(i)out<<',';one(cases[i].first,cases[i].second,out);out.flush();}
  out<<"],\"failures\":0}\n";
}
