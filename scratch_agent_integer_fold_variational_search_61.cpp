#include <algorithm>
#include <chrono>
#include <iostream>
#include <vector>
using namespace std;
struct State { vector<int> x,a; };
int objective(const vector<int>& a){int m=a.size()-1,s=0,v=0;for(int j=1;j<=m;j++){s+=a[j];v=max(v,s+(m-j)*a[j]);}return v;}
State apply(const State&s,int q){State t=s;int r=q/2;for(int e=1;e<(int)s.x.size();e++){int d=(s.x[e]+r)/q;t.a[e]+=d;t.x[e]=abs(s.x[e]-q*d);}return t;}
struct Search {
 int m,best; vector<int> bestword,path; long long nodes=0,leaves=0,pruned=0; bool ratiofail=false,zerofail=false; int maxratio_num=1,maxratio_den=1;
 void assess(const State&s){vector<int>a=s.a;for(int e=1;e<=m;e++)a[e]+=s.x[e];int v=objective(a);if(v<best){best=v;bestword=path;bestword.push_back(1);}leaves++;}
 void visit(int q,const State&s){nodes++;assess(s);if(q<3)return;
  vector<int>lower=s.a;int xmax=0;for(int e=1;e<=m;e++){xmax=max(xmax,s.x[e]);if(s.x[e])lower[e]+=s.x[e]%2?1:2;}
  if(objective(lower)>=best){pruned++;return;}if(q>=2*xmax+1){visit(q-2,s);return;}
  path.push_back(q);State t=apply(s,q);visit(q-2,t);path.pop_back();visit(q-2,s);
 }
 Search(int mm):m(mm),best(1<<30){}
 void run(){State s;for(int e=0;e<=m;e++){s.x.push_back(e);s.a.push_back(0);}visit(2*m-1,s);cout<<m<<" "<<best<<" "<<nodes<<" "<<pruned<<" ";for(int q:bestword)cout<<q<<",";cout<<"\n";}
};
int main(int argc,char**argv){int lim=argc>1?atoi(argv[1]):22;for(int m=1;m<=lim;m++){Search s(m);s.run();}}
