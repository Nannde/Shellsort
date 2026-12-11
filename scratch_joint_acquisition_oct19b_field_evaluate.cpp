// Fresh candidate evaluation, includes only the live analytic fee evaluator.
#define main live_search_main_unused
#include "scratch_root_oct19_field_search.cpp"
#undef main
#include <iomanip>
int main(){
 cin>>q;n=2*q;vector<int>p(n);for(int&i:p)cin>>i;
 H.resize(n+1);for(int i=1;i<=n;i++)H[i]=H[i-1]+1./i;
 auto z=evaluate(p,false);vector<int>pa(n);iota(pa.begin(),pa.end(),0);
 auto find=[&](int a){while(pa[a]!=a){pa[a]=pa[pa[a]];a=pa[a];}return a;};
 for(int i=0;i<q;i++)for(int j=i+1;j<q;j++)if(p[i]>p[q+j])pa[find(i)]=find(q+j);
 vector<vector<int>>g(n);for(int i=0;i<n;i++)g[find(i)].push_back(i);
 double entry=0,drift=0;int largest=0;
 for(auto&slots:g)if(slots.size()>1){
  int m=slots.size();largest=max(largest,m);vector<int>keys;for(int a:slots)keys.push_back(p[a]);sort(keys.begin(),keys.end());
  auto rank=[&](int key){return int(lower_bound(keys.begin(),keys.end(),key)-keys.begin());};
  for(int v=1;v<m;v++){int aa=0,bb=0;for(int a:slots){aa+=(a<q&&rank(p[a])>=v);bb+=(a>=q&&rank(p[a])<v);}entry+=double(min(aa,bb))/min(v,m-v);}
  for(int a:slots)if(a<q)for(int b:slots)if(b>=q&&a<b-q&&p[a]>p[b]){
   int lo=rank(p[b]),hi=rank(p[a]);for(int v=lo+1;v<=hi;v++)drift+=1./min(v,m-v);
  }
 }
 cout<<setprecision(17)<<"q "<<q<<" V "<<z.value<<" Vdrift "<<z.drop<<" W "<<z.w<<" componentPsi "<<entry<<" Psidrift "<<drift<<" largest "<<largest<<"\n";
}
