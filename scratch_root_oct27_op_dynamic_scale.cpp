// Independent integer implementation of actual inert-helper pruning.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>
#include <stdexcept>
using U=uint64_t;using I=int64_t;
U inv(U a,U H){U x=1;for(int k=0;k<6;++k)x*=2-a*x;return x&(H-1);}
I ceildiv(I a,I b){return a>=0?(a+b-1)/b:a/b;}
void join(std::vector<U>&w,U g,U H){U d=std::gcd(H,g),len=H/d;for(U r=0;r<d;++r){U a=r;for(U i=0;i<2*len;++i){U b=(a+g)&(H-1);w[b]=std::min(w[b],w[a]+g);a=b;}}}
void solve(int h,int t){
 U H=U(1)<<h,B=U(1)<<t,p=B-3,L=B+3,c=1,mul=inv((-p)&(H-1),H);
 int J=0,A=0;for(U pow=1;pow<H;pow*=p)++J;for(U pow=1;pow<L;pow*=3)++A;
 std::vector<U>w(H);for(U r=0;r<H;++r)w[r]=r*(H+1);
 std::vector<I>old(h);for(int v=0;v<h;++v)old[v]=U(1)<<v;
 std::vector<U>word;std::vector<int>rowcounts;std::vector<U>rowholes;int inert=0;
 for(int j=0;j<J;++j){U cn=c*mul&(H-1);std::vector<I>q(h),r(h);for(int v=0;v<h;++v)r[v]=(cn<<v)&(H-1);int start=word.size();U holes=0;
  for(int v=h-1;v>=0;--v){I rn=v+1<h?r[v+1]:0,rf=v+t<h?r[v+t]:0,qn=v+1<h?q[v+1]:0,qf=v+t<h?q[v+t]:0,ro=(c<<v)&(H-1);
   I k2=(2*r[v]-rn)/I(H),kl=(I(L)*r[v]-ro-2*rf)/I(H);
   q[v]=std::max({I(1),ceildiv(qn-k2,2),ceildiv(old[v]+2*qf-kl,L)});
   U g=H*q[v]+r[v],pow=1;for(int b=1;b<A;++b)pow*=3;int before=word.size();
   for(U m=1;m<L;m+=2)holes+=(m*g<w[m*g&(H-1)]);
   for(int b=A-1;b>=0;--b,pow/=3){U z=pow*g;if(z>=w[z&(H-1)])continue;if(2*z<w[2*z&(H-1)]||3*z<w[3*z&(H-1)])throw std::runtime_error("parent");word.push_back(z);join(w,z,H);}
   if(g<w[g&(H-1)])throw std::runtime_error("exit");inert+=before==int(word.size());
  }rowcounts.push_back(int(word.size())-start);rowholes.push_back(holes);old=q;c=cn;
 }
 std::cout<<"{\"h\":"<<h<<",\"t\":"<<t<<",\"rows\":"<<J<<",\"depth\":"<<A<<",\"raw_passes\":"<<h*J*A<<",\"surviving_passes\":"<<word.size()<<",\"fully_inert_macros\":"<<inert<<",\"conductor\":"<<*std::max_element(w.begin(),w.end())-H+1<<",\"row_counts\":[";
 for(size_t j=0;j<rowcounts.size();++j){if(j)std::cout<<',';std::cout<<rowcounts[j];}std::cout<<"],\"row_odd_holes\":[";for(size_t j=0;j<rowholes.size();++j){if(j)std::cout<<',';std::cout<<rowholes[j];}std::cout<<"],\"word\":[";for(size_t j=0;j<word.size();++j){if(j)std::cout<<',';std::cout<<word[j];}std::cout<<"]}"<<std::endl;
}
int main(){for(int h:{6,8,10,12,14,16,18,20}){int t=0;for(int a=h;a>1;a>>=1)++t;t=std::max(3,t);solve(h,t);if(h>=16)solve(h,t+1);}return 0;}
