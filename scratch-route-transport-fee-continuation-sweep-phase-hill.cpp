#include <algorithm>
#include <cassert>
#include <cmath>
#include <fstream>
#include <iostream>
#include <numeric>
#include <random>
#include <vector>
using ll=long long;
int v2(ll g){return __builtin_ctzll(g);}
std::vector<ll> build(int q){std::vector<ll>w(q),out;for(int r=0;r<q;r++)w[r]=1LL*r*(q+1);for(int i=0;i<q;i++){int x=i^(i>>1),r=0;for(int t=1;t<q;t*=2){r=2*r+(x&1);x/=2;}if(!r)continue;ll lower=std::max({(w[2*r%q]+1)/2,(w[3*r%q]+2)/3,1LL*r});ll g=r+q*std::max(0LL,(lower-r+q-1)/q);if(g>=w[r])continue;assert(2*g>=w[2*g%q]&&3*g>=w[3*g%q]);auto nw=w;for(int k=0;k<q;k++)nw[k]=std::min(w[k],g+w[(k-g%q+q)%q]);w.swap(nw);out.push_back(g);}return out;}
struct Score {int fee=0,rank=0,degree=0;};
Score evaluate(const std::vector<int>&z,const std::vector<ll>&word){int q=z.size();std::vector<ll>a(q),e(q),u(q),out(q);for(int r=1;r<q;r++)a[r]=a[r-1]+1-z[r];std::vector<int>pos,original,f;for(int r=0;r<q;r++)if(z[r]){pos.push_back(r);original.push_back(r);f.push_back(0);}int degree=v2(word[0]);Score best;for(ll g:word){if(v2(g)!=degree){std::fill(f.begin(),f.end(),0);degree=v2(g);}int s=g%q;ll t=g/q;for(int r=0;r<q;r++){e[r]=a[r]-a[(r-s+q)%q]-t-(r<s);u[r]=std::max(0LL,e[r]);}for(int j=0;j<int(pos.size());j++){int r=pos[j];bool L=e[r]>=0,R=e[(r+s)%q]>0;assert(!(L&&R));f[j]+=L;pos[j]=(r-s*L+s*R+q)%q;if(f[j]>best.fee)best={f[j],original[j],degree};}for(int r=0;r<q;r++)out[r]=a[r]-u[r]+u[(r+s)%q];a.swap(out);}return best;}
int main(int argc,char**argv){int q=argc>1?std::stoi(argv[1]):512,T=argc>2?std::stoi(argv[2]):400;auto word=build(q);std::mt19937 rng(171078+q);Score best;std::vector<int>witness;for(int rep=0;rep<3;rep++){std::vector<int>z(q);if(rep==0){for(int r=q/2;r<q;r++)z[r]=2;z[q-1]++;}else if(rep==1)z[0]=q+1;else{for(int r=0;r<q+1;r++)z[rng()%q]++;}auto cur=evaluate(z,word);for(int trial=0;trial<T;trial++){int i=rng()%q,j=rng()%q;if(z[i]==0)continue;int amount=1;if((rng()%10)==0)amount=1+rng()%z[i];z[i]-=amount;z[j]+=amount;auto next=evaluate(z,word);double temp=std::max(.08,.9*(1.-double(trial)/T));if(next.fee>=cur.fee||std::generate_canonical<double,32>(rng)<std::exp((next.fee-cur.fee)/temp))cur=next;else{z[i]+=amount;z[j]-=amount;}if(cur.fee>best.fee){best=cur;witness=z;std::cout<<"q="<<q<<" phasefee="<<best.fee<<" marker="<<best.rank<<" v2="<<best.degree<<" trial="<<trial<<std::endl;}}}std::ofstream f("scratch-route-transport-fee-continuation-sweep-phase-hill-"+std::to_string(q)+".txt");f<<q<<" "<<best.rank<<" "<<best.degree<<" "<<best.fee<<"\n";for(int z:witness)f<<z<<" ";f<<"\n";}
