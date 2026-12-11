#include <algorithm>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <random>
#include <string>
#include <vector>
using namespace std;
using ll=long long;

ll divfloor(ll x,ll H){ll q=x/H,r=x%H; return q-(r<0);}
int mod(ll x,int H){int r=x%H;return r<0?r+H:r;}
struct Program{int H,B,ell;vector<ll> gaps;};
struct Run{ll cost;vector<ll> nodes,output;};

Run run(const Program&p,const vector<ll>&source){
  int H=p.H;vector<ll> F=source, next(H);vector<int> out(H),in(H),seen(H);
  Run result;result.cost=0;
  for(ll g:p.gaps){
    fill(out.begin(),out.end(),0);fill(in.begin(),in.end(),0);fill(seen.begin(),seen.end(),0);
    for(int r=0;r<H;r++){
      for(int k=1;k<p.ell;k+=2){
        ll pos=r+k*g;int s=mod(pos,H);ll val=F[s]+divfloor(pos,H)*H;
        if(F[r]>val){out[r]++;in[s]++;}
      }
    }
    ll cost=0;
    for(int r=0;r<H;r++){
      if(out[r]&&in[r]){cerr<<"source/sink violation\n";exit(2);}
      ll dest=r+g*(out[r]-in[r]);int s=mod(dest,H);
      if(seen[s]++){cerr<<"endpoint collision\n";exit(3);}
      next[s]=F[r]-divfloor(dest,H)*H;cost+=out[r];
    }
    F.swap(next);result.cost+=cost;result.nodes.push_back(cost);
  }
  result.output=move(F);return result;
}

bool holds_entry(const vector<ll>&F){
  int H=F.size();
  for(int r=0;r<H;r++){
    ll rhs=(r+1<H)?H+F[r+1]:2LL*H+F[0];
    if(rhs<=F[r])return false;
  }
  return true;
}

int main(int argc,char**argv){
  if(argc<5)return 1;
  ifstream f(argv[1]);Program p;int m;f>>p.H>>p.B>>p.ell>>m;
  p.gaps.resize(m);for(auto&g:p.gaps)f>>g;
  int iterations=stoi(argv[2]);uint64_t seed=stoull(argv[3]);string output=argv[4];
  mt19937_64 rng(seed);int H=p.H;
  vector<ll> F(H),bestF;vector<int> index(H);
  int style=argc>5?stoi(argv[5]):1;
  vector<int> chips(H,0);
  if(style==2)for(int i=0;i<H;i++)chips[rng()%H]++;
  if(style==4)for(int i=0;i<4;i++)chips[rng()%H]+=H/4;
  ll height=0;
  for(int r=0;r<H;r++){
    F[r]=style==0?r:style==1?-(ll)(H-1)*r:r+H*height;
    height+=chips[r]-1;
  }
  if(!holds_entry(F))return 4;
  for(int r=0;r<H;r++)index[mod(F[r],H)]=r;
  ll current=run(p,F).cost,best=current,initial=current;bestF=F;
  ll valid=0,accepted=0,up=0,maxdelta=0;
  uniform_real_distribution<double> unit(0,1);
  for(int it=0;it<iterations;it++){
    int a=rng()%H,b=(a+1)%H,r=index[a],s=index[b];F[r]++;F[s]--;
    if(!holds_entry(F)){F[r]--;F[s]++;continue;}
    valid++;ll candidate=run(p,F).cost,delta=candidate-current;
    maxdelta=max(maxdelta,llabs(delta));
    if(llabs(delta)>1){cerr<<"wholeword Lipschitz violation "<<delta<<"\n";return 5;}
    double phase=double(it%max(1,iterations/5))/max(1,iterations/5);
    double temperature=.02+1.2*(1-phase);
    bool take=delta>=0 || unit(rng)<exp(delta/temperature);
    if(take){
      accepted++;up+=delta>0;current=candidate;index[a]=s;index[b]=r;
      if(current>best){best=current;bestF=F;}
    }else{F[r]--;F[s]++;}
  }
  auto result=run(p,bestF);ofstream o(output);
  o<<"{\"H\":"<<H<<",\"B\":"<<p.B<<",\"ell\":"<<p.ell
   <<",\"iterations\":"<<iterations<<",\"seed\":"<<seed<<",\"start_style\":"<<style
   <<",\"initial_cost_per_period\":"<<initial<<",\"best_cost_per_period\":"<<best
   <<",\"valid_moves\":"<<valid<<",\"accepted\":"<<accepted<<",\"up_steps\":"<<up
   <<",\"max_lipschitz_delta\":"<<maxdelta<<",\"gaps\":[";
  for(int i=0;i<m;i++)o<<(i?",":"")<<p.gaps[i];o<<"],\"node_costs\":[";
  for(int i=0;i<m;i++)o<<(i?",":"")<<result.nodes[i];o<<"],\"F\":[";
  for(int i=0;i<H;i++)o<<(i?",":"")<<bestF[i];o<<"]}\n";
  cout<<"H="<<H<<" B="<<p.B<<" initial/period="<<initial<<" best/period="<<best
      <<" ratio_to_HhB="<<double(best)/(H*m*p.B)<<" nodes/key=";
  for(auto x:result.nodes)cout<<double(x)/H<<",";cout<<"\n";
}
