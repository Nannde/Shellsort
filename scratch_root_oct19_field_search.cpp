// Fresh candidate discovery only; no registered verifier imports.
#include <algorithm>
#include <cmath>
#include <iostream>
#include <numeric>
#include <random>
#include <vector>
using namespace std;
struct Result {double score,value,drop; int w; vector<int> t;};
int q,n;double C=10; bool logarithmic=false; double softBeta=0; vector<double> H;
double combine(double a,double b){
 if(softBeta<=0)return min(a,b);
 if(a>1e90)return b;if(b>1e90)return a;
 double z=min(a,b);return z-log1p(exp(-softBeta*abs(a-b)))/softBeta;
}
double fee(int d,int m){return logarithmic?log((d+1.)/(m+1.)):H[d]-H[m];}
vector<vector<double>> costs(const vector<int>&p){
 vector<vector<double>> f(q,vector<double>(n+1));vector<int> suffix(n+1),prefix(n+1);
 for(int i=q-1;i>=0;i--){for(int t=p[q+i]+1;t<=n;t++)suffix[t]++;
  int d=suffix[p[i]];
  for(int t=0;t<=p[i];t++)f[i][t]=C+fee(d,suffix[t]);
 }
 for(int i=0;i<q;i++){for(int t=0;t<=p[i];t++)prefix[t]++;
  int d=prefix[p[q+i]+1];
  for(int t=p[q+i]+1;t<=n;t++)f[i][t]=C+fee(d,prefix[t]);
 }return f;
}
Result evaluate(const vector<int>&p,bool frozen){
 auto f=costs(p);vector<double> prev(n+1);vector<vector<int>> back(q,vector<int>(n+1));
 if(softBeta>0)for(int t=1;t<=n;t++)prev[t]=1e100;
 for(int i=0;i<q;i++){double best=1e100;int at=0;vector<double> cur(n+1);
  for(int t=0;t<=n;t++){if(softBeta<=0){if(prev[t]<best){best=prev[t];at=t;}}else best=combine(best,prev[t]);cur[t]=best+f[i][t];back[i][t]=at;}prev=cur;
 }
 int at=min_element(prev.begin(),prev.end())-prev.begin();double value=prev[at];if(softBeta>0){value=1e100;for(double z:prev)value=combine(value,z);}vector<int>t(q);
 for(int i=q-1;i>=0;i--){t[i]=at;at=back[i][at];}
 double drop=0;int w=0;
 for(int d=1;d<q;d++){auto pp=p;for(int i=0;i<q-d;i++)if(pp[i]>pp[q+i+d]){swap(pp[i],pp[q+i+d]);w++;}
  auto ff=costs(pp);double post=0;
  if(frozen){for(int i=0;i<q;i++)post+=ff[i][t[i]];}
  else{vector<double> dp(n+1);if(softBeta>0)for(int k=1;k<=n;k++)dp[k]=1e100;for(int i=0;i<q;i++){double best=1e100;for(int k=0;k<=n;k++){best=combine(best,dp[k]);dp[k]=best+ff[i][k];}}post=1e100;for(double z:dp)post=combine(post,z);}
  drop+=value-post;
 }return {w?drop/w:1e9,value,drop,w,t};
}
int main(int argc,char**argv){q=argc>1?atoi(argv[1]):32;n=2*q;int steps=argc>2?atoi(argv[2]):10000;int seed=argc>3?atoi(argv[3]):191019;bool frozen=argc>4?atoi(argv[4]):true;
 C=argc>5?atof(argv[5]):10;logarithmic=argc>6?atoi(argv[6]):false;
 softBeta=argc>7?atof(argv[7]):0;
 H.resize(n+1);for(int i=1;i<=n;i++)H[i]=H[i-1]+1./i;
 mt19937 rng(seed);uniform_real_distribution<double> unit(0,1);vector<int>p(n);iota(p.begin(),p.end(),0);shuffle(p.begin(),p.end(),rng);
 auto canonical=[&](vector<int>&v){for(int i=0;i<q;i++)if(v[i]>v[q+i])swap(v[i],v[q+i]);};canonical(p);
 auto cur=evaluate(p,frozen);auto best=cur;auto witness=p;
 for(int s=0;s<steps;s++){
  if(s%2000==0){shuffle(p.begin(),p.end(),rng);canonical(p);cur=evaluate(p,frozen);}
  auto pp=p;int a=rng()%n,b=rng()%n;swap(pp[a],pp[b]);canonical(pp);auto z=evaluate(pp,frozen);
  double temp=.001+.12*(1.-(s%2000)/2000.);
  if(z.score<cur.score||unit(rng)<exp(min(0.,(cur.score-z.score)/temp))){p=pp;cur=z;}
  if(z.w&&z.score<best.score){best=z;witness=pp;}
  if(best.score<0)break;
 }
 cout<<"q "<<q<<" C "<<C<<" log "<<logarithmic<<" softBeta "<<softBeta<<" frozen "<<frozen<<" score "<<best.score<<" value "<<best.value<<" drop "<<best.drop<<" W "<<best.w<<"\nL ";
 for(int i=0;i<q;i++)cout<<witness[i]<<",";cout<<"\nR ";for(int i=q;i<n;i++)cout<<witness[i]<<",";cout<<"\nt ";for(int t:best.t)cout<<t<<",";cout<<endl;
}

