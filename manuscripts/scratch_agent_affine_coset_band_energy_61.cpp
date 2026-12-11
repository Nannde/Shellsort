#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
using ll=long long;

ll mergecount(vector<int>& a,vector<int>& tmp,int lo,int hi){
 if(hi-lo<2)return 0;
 int mid=(lo+hi)/2;ll w=mergecount(a,tmp,lo,mid)+mergecount(a,tmp,mid,hi);
 int i=lo,j=mid,k=lo;
 while(i<mid||j<hi){
  if(j==hi||(i<mid&&a[i]<a[j]))tmp[k++]=a[i++];
  else{tmp[k++]=a[j++];w+=mid-i;}
 }
 copy(tmp.begin()+lo,tmp.begin()+hi,a.begin()+lo);return w;
}
int main(){
 int n,m,d,r,prefix;cin>>n>>m>>d>>r>>prefix;
 vector<int> qs(r),v(d);for(auto& q:qs)cin>>q;
 vector<vector<int>> expected(r,vector<int>(d));
 for(auto& row:expected)for(auto& value:row)cin>>value;
 vector<int> pi(d),res(d);iota(res.begin(),res.end(),0);
 sort(res.begin(),res.end(),[&](int a,int b){int ha=min(a,d-1-a),hb=min(b,d-1-b);return ha!=hb?ha>hb:a<b;});
 for(int k=0;k<d;k++)pi[res[k]]=k;
 ll sh=0;for(int a=0;a<d;a++)sh+=min(a,d-1-a);
 for(int a=0;a<d;a++)v[a]=m*min(a,d-1-a)+pi[a]-a-(m/d)*sh;
 vector<pair<int,int>> keyed(n);for(int i=0;i<n;i++)keyed[i]={i+v[i%d],i};
 sort(keyed.begin(),keyed.end());vector<int> rank(n),raw(n),key(n);
 for(int a=0;a<n;a++){rank[keyed[a].second]=a;key[a]=keyed[a].first;}
 for(int i=0;i<n;i++)raw[i]=key[rank[i]];
 ll F=0;uint64_t hash=1469598103934665603ULL;
 int maxerror=0;
 for(int i=0;i<n;i++){F+=abs(rank[i]-i);hash^=rank[i];hash*=1099511628211ULL;}
 vector<int> position(n),height(m),frequency(n/m+2);
 for(int i=0;i<n;i++){position[rank[i]]=i;maxerror=max(maxerror,abs(rank[i]-i));}
 frequency[0]=m;int low=0,high=0,maxrange=0;
 for(int a=0;a<n;a++){
  int s=position[a]%m,old=height[s]++;frequency[old]--;frequency[old+1]++;
  high=max(high,old+1);while(frequency[low]==0)low++;
  maxrange=max(maxrange,high-low);
 }
 auto pass=[&](int q){
  ll w=0;vector<int>a,tmp;
  for(int start=0;start<min(q,n);start++){
   a.clear();for(int i=start;i<n;i+=q)a.push_back(rank[i]);tmp.resize(a.size());
   w+=mergecount(a,tmp,0,a.size());int k=0;for(int i=start;i<n;i+=q)rank[i]=a[k++];
  }
  return w;
 };
 if(prefix){
  // Execute representative completed prefix passes; audit every eligible old
  // lag by its comparison condition, without redundantly sorting no-op chains.
  for(int g : {2*m-1,3*m/2,m+1,m,m-1})assert(pass(g)==0);
  for(int g=2*m-1;g>=m-1;g--)if(g%d==0||g%d==1||g%d==d-1)
   for(int a=0;a<d;a++)assert(g+v[(a+g)%d]-v[a]>0);
 }
 cout<<"SOURCE "<<F<<" "<<hash<<" "<<maxerror<<" "<<maxrange<<"\n";
 ll total=0;
 int stage=0;
 for(int q:qs){
  ll w=pass(q);total+=w;
  for(int i=0;i<n;i++)raw[i]=key[rank[i]];
  cout<<"PASS "<<q<<" "<<w<<" ";
  // Emit the central d-period and its minimum mismatch distance from an endpoint.
  int center=(n/2/d)*d;for(int a=0;a<d;a++)cout<<raw[center+a]-center-a<<" ";
  int deepest=-1,mismatches=0;
  for(int i=0;i<n;i++)if(raw[i]-i!=expected[stage][i%d]){
   deepest=max(deepest,min(i,n-1-i));mismatches++;
  }
  cout<<deepest<<" "<<mismatches<<"\n";stage++;
 }
 cout<<"TOTAL "<<total<<"\n";
}
