// UNREGISTERED diagnostic. Enumerate actual H-order linear extensions directly.
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <vector>
#include <functional>
using namespace std;
struct Row {unsigned mask;array<unsigned,6> child;uint64_t source;};
int main(int argc,char**argv){int H=argc>1?stoi(argv[1]):6;if(H<2||H>6)return 3;
 vector<array<int,3>>edges;for(int d=0;d<H;d++)for(int i=0;i<H-d;i++)edges.push_back({i,H+i+d,d});
 auto maskof=[&](const vector<int>&a){unsigned z=0;for(unsigned e=0;e<edges.size();e++)if(a[edges[e][0]]>a[edges[e][1]])z|=1u<<e;return z;};
 vector<Row> rows;vector<int>x(2*H,-1);uint64_t cases=0;ofstream selected("tmp-root-heldH-critical-inputs-459.tsv");uint64_t selectedCount=0;
 function<void(int)> visit=[&](int k){if(k==2*H){Row r{};r.mask=maskof(x);for(int d=0;d<H;d++){auto a=x;for(int i=0;i<H-d;i++)if(a[i]>a[H+i+d])swap(a[i],a[H+i+d]);r.child[d]=maskof(a);if(r.child[d]&~r.mask)throw 1;}for(int i=0;i<2*H;i++)r.source|=uint64_t(x[i])<<(4*i);if(H==6&&(r.mask==2096832||r.mask==2084544)){selected<<r.source<<'\n';selectedCount++;}rows.push_back(r);cases++;return;}
  for(int i=0;i<2*H;i++)if(x[i]<0&&(i<H||x[i-H]>=0)){x[i]=k;visit(k+1);x[i]=-1;}};
 visit(0);sort(rows.begin(),rows.end(),[](const Row&a,const Row&b){return a.mask<b.mask||(a.mask==b.mask&&a.child<b.child);});
 rows.erase(unique(rows.begin(),rows.end(),[](const Row&a,const Row&b){return a.mask==b.mask&&a.child==b.child;}),rows.end());
 ofstream o("tmp-root-heldH-graph-459-H"+to_string(H)+".tsv");for(auto&r:rows){o<<r.mask;for(int d=0;d<H;d++)o<<'\t'<<r.child[d];o<<'\t'<<r.source<<'\n';}cout<<"H "<<H<<" ordinary inputs "<<cases<<" unique transitions "<<rows.size()<<" selected "<<selectedCount<<endl;
}
