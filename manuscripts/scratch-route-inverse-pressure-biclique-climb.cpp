#include <vector>
#include <algorithm>
#include <iostream>
#include <numeric>
#include <random>
#include <chrono>
using namespace std;
vector<int> gray(int n){if(n==1)return{0};auto v=gray(n/2);vector<int>w;for(int x:v)w.push_back(2*x);reverse(v.begin(),v.end());for(int x:v)w.push_back(2*x+1);return w;}
int cost(vector<int> p,const vector<pair<int,int>>&E){int w=0;for(auto[i,j]:E)if(p[i]>p[j]){swap(p[i],p[j]);++w;}return w;}
int main(int argc,char**argv){mt19937 rng(91813);for(int n:{16,32,64,128,256}){vector<pair<int,int>>E;for(int d:gray(n))for(int i=0;i<n/2;++i){int j=i+d-(n/2-1);if(j>=0&&j<n/2)E.push_back({i,j+n/2});}vector<int> p(n),bestp;int best=-1;auto until=chrono::steady_clock::now()+chrono::seconds(argc>1?stoi(argv[1]):10);while(chrono::steady_clock::now()<until){iota(p.begin(),p.end(),0);shuffle(p.begin(),p.end(),rng);int w=cost(p,E);for(int t=0;t<n*300;++t){int i=rng()%n,j=rng()%n;if(i==j)continue;swap(p[i],p[j]);int nw=cost(p,E);if(nw>=w||rng()%10000<8)w=nw;else swap(p[i],p[j]);if(w>best){best=w;bestp=p;}}}cout<<"n="<<n<<" max_found="<<best<<" rho="<<double(best)/n<<" source=[";for(int k=0;k<n;++k)cout<<(k?",":"")<<bestp[k];cout<<"]\n"<<flush;}}
