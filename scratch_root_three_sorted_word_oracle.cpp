#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <sstream>
#include <string>
#include <vector>
using namespace std;
struct Edge {int target;uint16_t w,c;};
int main(int argc,char**argv){
 if(argc!=2){cerr<<"size argument required\n";return 2;}
 int N=stoi(argv[1]);
 if(N<3||N>120){cout<<"UNKNOWN size cap\n";return 0;}
 array<int,3>L;for(int r=0;r<3;r++)L[r]=(N+2-r)/3;
 int s0=L[0]+1,s1=L[1]+1,S=s0*s1*(L[2]+1),E=3*S;
 if(uint64_t(N)*E*sizeof(Edge)>700ULL*1024*1024){cout<<"UNKNOWN memory cap\n";return 0;}
 auto encode=[&](array<int,3>a){return a[0]+s0*(a[1]+s1*a[2]);};
 vector<array<int,3>> states(S);
 for(int id=0;id<S;id++){int t=id;states[id]={t%s0,(t/s0)%s1,t/(s0*s1)};}
 vector<vector<Edge>> maps(N);
 for(int g=1;g<N;g++){
  if(g%3==0)continue;
  maps[g].resize(E);
  for(int id=0;id<S;id++){
   auto a=states[id];vector<int>count(g,0);
   // Independent literal LOW-set construction, no modular inverse formula.
   for(int r=0;r<3;r++)for(int k=0;k<a[r];k++)count[(r+3*k)%g]++;
   array<int,3>b={0,0,0};
   for(int r=0;r<g;r++)for(int j=0;j<count[r];j++)b[(r+g*j)%3]++;
   assert(b[0]<=L[0]&&b[1]<=L[1]&&b[2]<=L[2]);
   int next=encode(b);
   for(int r=0;r<3;r++){
    Edge z{0,0,0};
    if(a[r]<L[r]){
     int site=r+3*a[r],before=0;
     for(int t=0;t<3;t++)for(int k=0;k<a[t];k++){
      int pos=t+3*k;
      if(pos<site&&(site-pos)%g==0)before++;
     }
     int moved=site/g-before;
     int post=site%g+g*count[site%g],color=post%3;
     assert(b[color]<L[color]);
     assert(post==color+3*b[color]);
     z={3*next+color,uint16_t(moved),uint16_t(moved+(before>0))};
    }
    maps[g][3*id+r]=z;
   }
  }
 }
 vector<int>fw(E),fc(E),nw(E),nc(E),dw(S),dc(S);
 vector<uint8_t>choice(S);
 cout<<"READY "<<N<<" "<<S<<"\n"<<flush;
 string line;
 while(getline(cin,line)){
  istringstream in(line);vector<int>word;int g;
  while(in>>g)word.push_back(g);
  if(word.empty())continue;
  bool valid=true;for(int q:word)if(q<1||q>=N)valid=false;
  if(!valid){cout<<"ERROR illegal gap\n"<<flush;continue;}
  fill(fw.begin(),fw.end(),0);fill(fc.begin(),fc.end(),0);
  for(auto it=word.rbegin();it!=word.rend();it++){
   int q=*it;if(q%3==0)continue;
   auto &m=maps[q];
   for(int e=0;e<E;e++){
    nw[e]=m[e].w+fw[m[e].target];
    nc[e]=m[e].c+fc[m[e].target];
   }
   fw.swap(nw);fc.swap(nc);
  }
  fill(dw.begin(),dw.end(),0);fill(dc.begin(),dc.end(),0);
  for(int id=S-2;id>=0;id--){
   auto a=states[id];int vw=-1,vc=-1;uint8_t pick=0;
   for(int r=0;r<3;r++)if(a[r]<L[r]){
    auto b=a;b[r]++;int next=encode(b);
    int z=fw[3*id+r]+dw[next];
    if(z>vw){vw=z;pick=r;}
    vc=max(vc,fc[3*id+r]+dc[next]);
   }
   assert(vw>=0&&vc>=0);
   dw[id]=vw;dc[id]=vc;choice[id]=pick;
  }
  vector<int>x(N);array<int,3>a={0,0,0};
  for(int rank=0;rank<N;rank++){
   int id=encode(a),r=choice[id];
   x[r+3*a[r]]=rank;a[r]++;
  }
  cout<<"EXACT "<<dw[0]<<" "<<dc[0]<<" ";
  for(int i=0;i<N;i++)cout<<(i?",":"")<<x[i];
  cout<<"\n"<<flush;
 }
}
