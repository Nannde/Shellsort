// UNREGISTERED discovery only. Fixed input, uniform full color words.
// Paired halfrotation baseline; no source/word adaptivity in evaluation.
#include <algorithm>
#include <cmath>
#include <iostream>
#include <numeric>
#include <random>
#include <vector>
using namespace std;
long long cost(vector<int> a,const vector<int>& w,int H){
 long long ans=0;
 for(int d:w)for(int i=0;i<H-d;i++)if(a[i]>a[H+i+d]){swap(a[i],a[H+i+d]);ans++;}
 return ans;
}
int main(){
 mt19937 rng(440);vector<int> base7={8,6,9,10,11,12,13,0,1,2,3,4,7,5};
 vector<int> base10={10,6,11,14,12,15,16,17,18,19,0,1,2,3,4,7,5,8,13,9};
 for(int H:{70,140,280,560,1120}){
  vector<int> ref(2*H);for(int i=0;i<H;i++){ref[i]=H+i;ref[H+i]=i;}
  vector<vector<int>> xs;vector<string> names;
  for(auto bb:{base7,base10}){
   if(H%(bb.size()/2))continue;int k=H/(bb.size()/2);vector<int>a;
   for(int v:bb)for(int j=0;j<k;j++)a.push_back(v*k+j);
   xs.push_back(a);names.push_back("inflation"+to_string(bb.size()/2));
  }
  for(int q:{2,5,7,10,14,H/2,H})if(H%q==0){
   int t=H/q;vector<int>a(2*H);
   for(int i=0;i<2*H;i++)a[i]=2*t*(q-1-i%q)+i/q;
   xs.push_back(a);names.push_back("qmajor"+to_string(q));
  }
  vector<long double>s(xs.size(),0),ss(xs.size(),0);long double rb=0;
  int reps=400;vector<int>w(H);iota(w.begin(),w.end(),0);
  for(int z=0;z<reps;z++){
   shuffle(w.begin(),w.end(),rng);auto b=cost(ref,w,H);rb+=b;
   for(size_t j=0;j<xs.size();j++){auto v=cost(xs[j],w,H);long double d=v-b;s[j]+=d;ss[j]+=d*d;}
  }
  long double c=1;for(int k=1;k<=H/2;k++)c*=((long double)(2*k-1))/(2*k);
  long double exact=(H%2)?2*H+1-2*H*c:(2*H+1)*(1-c);
  for(size_t j=0;j<xs.size();j++){
   long double mean=s[j]/reps,var=max((long double)0,ss[j]/reps-mean*mean);
   cout<<H<<" "<<names[j]<<" paired_E/H="<<(double)((exact+mean)/H)
       <<" se/H="<<(double)(sqrt(var/reps)/H)<<" baseline_sample/H="<<(double)(rb/reps/H)<<"\n";
  }
  cout.flush();
 }
}
