#include <algorithm>
#include <cmath>
#include <fstream>
#include <iostream>
#include <random>
#include <string>
#include <vector>
using namespace std;
void med(int a,int b,vector<int>&v){if(a>=b)return;int m=(a+b)/2;v.push_back(m);med(a,m,v);med(m+1,b,v);}
struct Eval{int dual,fee,r,delta;};
Eval evaluate(const vector<int>&init,const vector<int>&word){
 int q=init.size(),mask=q-1;vector<int>z=init,e(q),u(q),zp(q),rs(q),f(q),score(q);for(int r=0;r<q;r++)rs[r]=z[r]?r:-1;
 for(int g:word){int t=g/q,s=g%q;if(!s)continue;int mass=0;for(int j=0;j<s;j++)mass+=z[(-j)&mask];e[0]=s-t-mass;int ma=e[0];
  for(int r=1;r<q;r++){e[r]=e[r-1]+z[(r-s)&mask]-z[r];ma=max(ma,e[r]);}if(ma<0)continue;
  for(int r=0;r<q;r++)u[r]=max(0,e[r]);
  for(int j=0;j<q;j++){int r=rs[j];if(r<0)continue;int l=e[r]>=0,rr=e[(r+s)&mask]>0;if(l&&rr)abort();f[j]+=l;rs[j]=(r-s*l+s*rr)&mask;}
  for(int r=0;r<q;r++){zp[r]=z[r]+u[r]-u[(r-1)&mask]-u[(r+s)&mask]+u[(r+s-1)&mask];if(zp[r]<0)abort();}z.swap(zp);
 }
 int bestscore=-100000000;for(int t=0;t<q;t++){int x=0;for(int j=0;j<q;j++)x-=init[j]*__builtin_popcount((j-t)&mask);score[t]=x;bestscore=max(bestscore,x);}
 Eval best{-100000000,0,0,0};for(int r=0;r<q;r++)if(init[r]){int after=-100000000;for(int t=0;t<q;t++)after=max(after,score[t]+__builtin_popcount((r-t)&mask)-__builtin_popcount((r+1-t)&mask));int d=after-bestscore;
  if(f[r]-d>best.dual||(f[r]-d==best.dual&&f[r]>best.fee))best={f[r]-d,f[r],r,d};}
 return best;
}
int main(int argc,char**argv){int q=argc>1?stoi(argv[1]):128,iters=argc>2?stoi(argv[2]):3000;string mode=argc>3?argv[3]:"median";mt19937 rng(20261018+q);vector<int>order,word;if(mode=="median")med(0,q,order);else{int k=__builtin_ctz((unsigned)q);for(int x=0;x<q;x++){int y=0;for(int j=0;j<k;j++)y=(y<<1)|((x>>j)&1);order.push_back(y);}}
 for(int C=q*q;C>pow(q,1.35);C/=2)for(int s:order)word.push_back(C/2+s);
 vector<int>cur(q),bestz;for(int j=0;j<q+1;j++)cur[rng()%q]++;Eval ce=evaluate(cur,word),be=ce;bestz=cur;
 for(int it=0;it<iters;it++){
  vector<int>next=cur;if(it%100==0){fill(next.begin(),next.end(),0);int ns=2+rng()%min(12,q-1);vector<int>support(ns);for(int&i:support)i=rng()%q;for(int j=0;j<q+1;j++)next[support[rng()%ns]]++;}
  else{int a=rng()%q;while(!next[a])a=rng()%q;int b=rng()%q;int n=(rng()%4==0?next[a]:1+rng()%max(1,next[a]/3));next[a]-=n;next[b]+=n;}
  Eval ne=evaluate(next,word);double temp=0.25+1.5*(1.0-double(it%100)/100);if(ne.dual>=ce.dual||double(rng())/rng.max()<exp((ne.dual-ce.dual)/temp)){cur.swap(next);ce=ne;}
  if(ne.dual>be.dual||(ne.dual==be.dual&&ne.fee>be.fee)){be=ne;bestz=next; // if accepted, next now contains old cur: correct below
   if(ce.dual==ne.dual&&ce.fee==ne.fee)bestz=cur;
   cerr<<q<<" "<<mode<<" iter "<<it<<" dual "<<be.dual<<" fee "<<be.fee<<" delta "<<be.delta<<"\n";
  }
 }
 // Re-evaluate the saved witness so bookkeeping can never create an unverified claim.
 be=evaluate(bestz,word);cout<<"{\"q\":"<<q<<",\"mode\":\""<<mode<<"\",\"iterations\":"<<iters<<",\"passes\":"<<word.size()<<",\"dual_residual\":"<<be.dual<<",\"marker_fee\":"<<be.fee<<",\"rank_delta_Hdigit\":"<<be.delta<<",\"marker_residue\":"<<be.r<<",\"chips\":[";
 for(int j=0;j<q;j++){if(j)cout<<",";cout<<bestz[j];}cout<<"],\"scope\":\"sampled actual common-prefix witness; no upper bound\"}\n";
}
