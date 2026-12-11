// Conditional m770 exact search. Fixed prefix is a reused proven necessity.
#include <algorithm>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <string>
#include <unordered_set>
#include <vector>
using namespace std;
int m=770,best=4300;uint64_t nodes=0,pruned=0,limit=2000000;
vector<int> fixedprofile,winner;unordered_set<string>seen;
vector<int>forced{1,3,9,27,81};
chrono::steady_clock::time_point start;
struct Exhausted{};
int act(int e,const vector<int>&w){int c=0;for(int q:w){int d=(e+q/2)/q;c+=d;e=abs(e-q*d);}return c;}
vector<int> envelope(const vector<int>&A){vector<int>L(m+1);int sum=0;for(int j=1;j<=m;++j){sum+=A[j];L[j]=max(L[j-1],sum+(m-j)*A[j]);}return L;}
bool prefixok(const vector<int>&A,int r){for(int j=0;j<=min(r,121);++j)if(A[j]!=fixedprofile[j])return false;return true;}
void dfs(int q,const vector<int>&A,vector<int>&w){
 ++nodes;if(nodes>limit||((nodes&1023)==0&&chrono::duration<double>(chrono::steady_clock::now()-start).count()>30))throw Exhausted{};
 auto L=envelope(A);if(prefixok(A,121)&&L[m]<best){best=L[m];winner=w;}
 for(int p=q+(q==1?2:4);p<=2*m-3;p+=2){int r=p/2;
  int required=0;for(int g:forced)if(g>q){required=g;break;}
  if(required && p>required)break;
  bool forbidden=false;for(int g:forced)if(g<p&&p<2*g+1){forbidden=true;break;}
  if(forbidden){++pruned;continue;}
  if(!prefixok(A,r)||L[r]>=best){++pruned;break;}
  vector<int>B(m+1);for(int e=0;e<=m;++e){int d=(e+r)/p;B[e]=d+A[abs(e-p*d)];}
  if(!prefixok(B,r+1)){++pruned;continue;}
  auto LB=envelope(B);if(LB[min(m,r+1)]>=best){++pruned;continue;}
  string key;key.push_back(char(p&255));key.push_back(char(p>>8));
  for(int e=0;e<=r;++e){key.push_back(char(B[e]&255));key.push_back(char(B[e]>>8));}
  if(!seen.insert(key).second)continue;
  w.push_back(p);dfs(p,B,w);w.pop_back();
 }
}
int main(){
 vector<int>seed{729,243,81,27,9,3,1};winner=seed;reverse(winner.begin(),winner.end());
 for(int e=0;e<=121;++e)fixedprofile.push_back(act(e,seed));
 vector<int>tail{81,27,9,3,1};
 vector<int>A(m+1);for(int e=0;e<=m;++e)A[e]=act(e,tail);
 vector<int>w{1,3,9,27,81};start=chrono::steady_clock::now();bool complete=true;
 try{dfs(81,A,w);}catch(Exhausted&){complete=false;}
 cout<<"{\"m\":770,\"complete\":"<<(complete?"true":"false")<<",\"best\":"<<best<<",\"nodes\":"<<nodes<<",\"prunes\":"<<pruned<<",\"states\":"<<seen.size()<<",\"word\":[";
 for(int i=int(winner.size())-1;i>=0;--i){cout<<winner[i];if(i)cout<<',';}
 cout<<"],\"seconds\":"<<chrono::duration<double>(chrono::steady_clock::now()-start).count()<<"}\n";
}
