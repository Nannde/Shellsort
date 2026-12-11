// UNREGISTERED graph-only Bellman envelope. Numerical doubles diagnostic only.
// Free same-graph relabelling is an ANALYSIS adversary, not actual Shellsort.
#include <algorithm>
#include <array>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
struct Row{unsigned mask;array<unsigned,6> child;};
int main(int argc,char**argv){int first=argc>1?stoi(argv[1]):2;int last=argc>2?stoi(argv[2]):5;
if(first<2||last>6||first>last)return 3;
for(int H=first;H<=last;H++){
 int N=2*H;vector<int>x(N);iota(x.begin(),x.end(),0);vector<Row>rows;
 vector<array<int,3>>edges;
 for(int d=0;d<H;d++)for(int i=0;i<H-d;i++)edges.push_back({i,H+i+d,d});
 auto maskof=[&](const vector<int>&a){unsigned z=0;for(int e=0;e<(int)edges.size();e++)if(a[edges[e][0]]>a[edges[e][1]])z|=1u<<e;return z;};
 do{
  bool held=true;for(int i=0;i<H;i++)if(x[i]>x[H+i])held=false;if(!held)continue;
  Row row{};row.mask=maskof(x);
  for(int d=0;d<H;d++){
   auto a=x;
   for(auto [i,j,c]:edges)if(c==d && a[i]>a[j])swap(a[i],a[j]);
   row.child[d]=maskof(a);if(row.child[d]&~row.mask)return 2;
  }rows.push_back(row);
 }while(next_permutation(x.begin(),x.end()));
 sort(rows.begin(),rows.end(),[](const Row&a,const Row&b){return a.mask<b.mask ||(a.mask==b.mask && a.child<b.child);});
 rows.erase(unique(rows.begin(),rows.end(),[](const Row&a,const Row&b){return a.mask==b.mask&&a.child==b.child;}),rows.end());
 vector<double>V(1u<<edges.size());vector<unsigned>arg(V.size());unsigned best=0;
 for(unsigned ri=0;ri<rows.size();ri++){
  auto row=rows[ri];double score=0;int colors=0;
  for(int d=0;d<H;d++){
   int fee=0;for(int e=0;e<(int)edges.size();e++)if(edges[e][2]==d &&(row.mask>>e&1))fee++;
   if(fee){colors++;score+=fee+V[row.child[d]];}
  }
  if(colors)score/=colors;
  if(score>V[row.mask]+1e-12){V[row.mask]=score;arg[row.mask]=ri;}
  if(V[row.mask]>V[best])best=row.mask;
 }
 cout<<"H="<<H<<" distinctTransitions="<<rows.size()<<" graphMax="<<V[best]<<" ratio="<<V[best]/H<<" mask="<<best<<endl;
}}
