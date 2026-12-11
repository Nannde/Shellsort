#include <vector>
#include <algorithm>
#include <iostream>
#include <numeric>
#include <random>
#include <chrono>
using namespace std;
mt19937 rng(9107);
vector<int> balanced(int n){if(n==1)return{0};auto a=balanced(n/2),b=balanced(n/2);int z=rng()%2;vector<int>w;for(int x:a)w.push_back(2*x+z);for(int x:b)w.push_back(2*x+1-z);return w;}
vector<pair<int,int>> edges(int n,const vector<int>& D){vector<pair<int,int>>E;for(int d:D)for(int i=0;i<n/2;++i){int j=i+d-(n/2-1);if(j>=0&&j<n/2)E.push_back({i,j+n/2});}return E;}
int cost(vector<int> p,const vector<pair<int,int>>&E){int w=0;for(auto[i,j]:E)if(p[i]>p[j]){swap(p[i],p[j]);++w;}return w;}
int main(){for(int n:{16,32,64}){int best=-1;vector<int>bp,bd;auto until=chrono::steady_clock::now()+chrono::seconds(8);while(chrono::steady_clock::now()<until){auto D=balanced(n);auto E=edges(n,D);vector<int>p(n);iota(p.begin(),p.end(),0);shuffle(p.begin(),p.end(),rng);int w=cost(p,E);for(int t=0;t<n*100;++t){int i=rng()%n,j=rng()%n;if(i==j)continue;swap(p[i],p[j]);int nw=cost(p,E);if(nw>=w||rng()%10000<20)w=nw;else swap(p[i],p[j]);if(w>best){best=w;bp=p;bd=D;}}}cout<<"n="<<n<<" max="<<best<<" source=[";for(int k=0;k<n;++k)cout<<(k?",":"")<<bp[k];cout<<"] word=[";for(int k=0;k<n;++k)cout<<(k?",":"")<<bd[k];cout<<"]\n"<<flush;}}
