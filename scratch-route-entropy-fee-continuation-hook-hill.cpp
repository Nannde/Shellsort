#define main gray_reference_main
#include "scratch-route-global-word-continuation-marker.cpp"
#undef main

struct Objective{long double value;int marker,fee;long double hookedge;};
std::vector<long double> hook_edges(const std::vector<int>&z){
 int m=z.size();std::vector<ll>a(m);for(int r=1;r<m;r++)a[r]=a[r-1]+z[r-1]-1;
 int root=std::min_element(a.begin(),a.end())-a.begin();
 std::vector<int>pa(m,-1),remain(m),size(m,1),last(m,-1),stack;
 for(int j=0;j<m;j++){
  int r=(root+j)%m;while(!stack.empty()&&!remain[stack.back()])stack.pop_back();
  if(!stack.empty()){int p=stack.back();pa[r]=p;--remain[p];last[p]=r;}
  stack.push_back(r);remain[r]=z[r];
 }
 for(int j=m-1;j>=0;j--){int r=(root+j)%m;if(pa[r]>=0)size[pa[r]]+=size[r];}
 assert(size[root]==m);std::vector<long double>d(m);
 for(int r=0;r<m;r++)if(z[r]){
  assert(last[r]>=0);int h=size[r]-size[last[r]],u=(r+m-1)%m,stop=(r==root?r:pa[r]);
  d[r]=std::log((long double)h/size[r]);
  while(u!=stop){assert(u>=0);d[r]+=std::log1p((long double)h/size[u]);u=pa[u];}
 }
 return d;
}
Objective score(const std::vector<int>&z,const std::vector<ll>&word){
 int m=z.size();std::vector<ll>a(m),e(m),u(m),out(m);for(int r=1;r<m;r++)a[r]=a[r-1]+z[r-1]-1;
 auto d=hook_edges(z);std::vector<int>ids,pos,fees;
 for(int r=0;r<m;r++)if(z[r]){ids.push_back(r);pos.push_back(r);fees.push_back(0);}
 for(ll g:word){
  int s=g%m;ll t=g/m;for(int r=0;r<m;r++){e[r]=a[r]-a[(r-s+m)%m]-t-(r<s);u[r]=std::max(0LL,e[r]);}
  for(int j=0;j<int(pos.size());j++){int r=pos[j];bool left=e[r]>=0,right=e[(r+s)%m]>0;assert(!(left&&right));fees[j]+=left;pos[j]=(r-s*left+s*right+m)%m;}
  for(int r=0;r<m;r++)out[r]=a[r]-u[r]+u[(r+s)%m];a.swap(out);
 }
 Objective best{-1,0,0,0};for(int j=0;j<int(ids.size());j++)if(fees[j]-d[ids[j]]>best.value)best={fees[j]-d[ids[j]],ids[j],fees[j],d[ids[j]]};return best;
}
int main(int argc,char**argv){
 int q=argc>1?std::stoi(argv[1]):256,iterations=argc>2?std::stoi(argv[2]):3000,restarts=argc>3?std::stoi(argv[3]):3;
 auto word=build(q,"gray");std::mt19937 rng(2026101733+q);Objective record{-1,0,0,0};std::vector<int>witness;
 for(int restart=0;restart<restarts;restart++){
  std::vector<int>z(q+1);int support=2+rng()%20;std::vector<int>sites(support);for(int&i:sites)i=rng()%(q+1);
  for(int i=0;i<q;i++)z[sites[rng()%support]]++;Objective current=score(z,word);
  for(int step=0;step<iterations;step++){
   int from=rng()%(q+1),to=rng()%(q+1);if(!z[from]||from==to){step--;continue;}
   --z[from];++z[to];Objective candidate=score(z,word);
   long double temperature=.05L*(1.L-step/(long double)iterations)+.003L;
   bool accept=candidate.value>=current.value||(long double)rng()/rng.max()<std::exp((candidate.value-current.value)/temperature);
   if(accept)current=candidate;else{++z[from];--z[to];}
   if(current.value>record.value){record=current;witness=z;}
  }
  std::cout<<"q="<<q<<" restart="<<restart<<" iterations="<<iterations<<" residual="<<double(record.value)<<" /lnq="<<double(record.value/std::log((long double)q))<<" fee="<<record.fee<<" d="<<double(record.hookedge)<<" marker="<<record.marker<<std::endl;
 }
 std::cout<<"witness=";for(int r=0;r<=q;r++)if(witness[r])std::cout<<r<<":"<<witness[r]<<",";std::cout<<std::endl;
}
