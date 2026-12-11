// Finite actual-input lower witnesses only. No exhaustive maximum or upper.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <random>
#include <vector>
using namespace std;
struct Pass{int g,h,c;bool exceptional;};
vector<int> gray(int n){if(n==1)return{0};auto a=gray(n/2);vector<int>b;for(int x:a)b.push_back(2*x);for(auto i=a.rbegin();i!=a.rend();++i)b.push_back(2*(*i)+1);return b;}
vector<Pass> word(int n,int B){int c=1;while(c<n)c*=B;vector<Pass>w;while(c>1){int h=c/B;for(int g:gray(c))if(h<=g&&g<c&&g<n){int low=g&-g;w.push_back({g,h,c,g==3*low&&3*g<c});}c=h;}return w;}
struct Fee{long long w=0,thin=0,thick=0,exceptional=0,C=0,scan=0;};
Fee run(vector<int>a,const vector<Pass>&word,bool verify=false){Fee f;int n=a.size();for(auto p:word){f.scan+=n-p.g;for(int i=p.g;i<n;i++){int j=i;while(j>=p.g){f.C++;if(a[j-p.g]<=a[j])break;int delta=a[j-p.g]-a[j];f.w++;if(p.exceptional)f.exceptional++;else if(delta<p.h)f.thin++;else f.thick++;swap(a[j-p.g],a[j]);j-=p.g;}}}if(verify&&!is_sorted(a.begin(),a.end()))abort();return f;}
int main(int argc,char**argv){int trials=argc>1?stoi(argv[1]):6000;mt19937_64 rng(20261027);for(int n:{32,64,128,256})for(int B:{2,4,8,16}){auto w=word(n,B);vector<int>best(n);iota(best.begin(),best.end(),0);Fee bf;for(int restart=0;restart<3;restart++){vector<int>a(n);iota(a.begin(),a.end(),0);shuffle(a.begin(),a.end(),rng);auto now=run(a,w);for(int it=0;it<trials;it++){int i=rng()%n,j=rng()%n;swap(a[i],a[j]);auto next=run(a,w);bool improve=next.thin>now.thin||(next.thin==now.thin&&next.w>=now.w);if(improve||rng()%1000<2)now=next;else swap(a[i],a[j]);if(now.thin>bf.thin||(now.thin==bf.thin&&now.w>bf.w)){bf=now;best=a;}}}bf=run(best,w,true);cout<<"{\"n\":"<<n<<",\"B\":"<<B<<",\"passes\":"<<w.size()<<",\"moves\":"<<bf.w<<",\"thin\":"<<bf.thin<<",\"thick\":"<<bf.thick<<",\"exceptional\":"<<bf.exceptional<<",\"comparisons\":"<<bf.C<<",\"scans\":"<<bf.scan<<",\"input\":[";for(int i=0;i<n;i++){if(i)cout<<',';cout<<best[i];}cout<<"]}"<<endl;}}
