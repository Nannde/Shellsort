#include <bits/stdc++.h>
using namespace std; int M=41,K=4; long long nodes=0; vector<int> qs; bool found=false; vector<int> path;
bool dfs(int idx,vector<int>&e,vector<int>&fee){nodes++; if(idx==(int)qs.size()){ // force q1
 vector<int> f=fee,ee=e;for(int x=1;x<=M;x++){int d=ee[x];f[x]+=abs(d);if(f[x]>K)return false;} found=true;path.push_back(1);return true;}
 // include branch first
 int q=qs[idx];auto ne=e,nf=fee;int r=(q-1)/2;bool ok=true;for(int x=1;x<=M;x++){int d=(ne[x]+r)/q;nf[x]+=abs(d);if(nf[x]>K)ok=false;ne[x]=abs(ne[x]-q*d);}if(ok){path.push_back(q);if(dfs(idx+1,ne,nf))return true;path.pop_back();}
 // skip
 return dfs(idx+1,e,fee);
}
int main(){for(int q=79;q>=3;q-=2)qs.push_back(q);vector<int>e(M+1),f(M+1);iota(e.begin(),e.end(),0);bool ok=dfs(0,e,f);cerr<<"ok "<<ok<<" nodes "<<nodes<<"\n";for(int q:path)cerr<<q<<",";cerr<<"\n";}
