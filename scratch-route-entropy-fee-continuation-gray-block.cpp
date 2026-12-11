#define main gray_reference_main
#include "scratch-route-global-word-continuation-marker.cpp"
#undef main

long double entropy_bank(const std::vector<ll>&v){
 int q=v.size();std::vector<ll>a(q),z(q);std::vector<int>pos(q,-1);
 auto f=[](ll x)->long double{assert(x>=0);return x?x*std::log((long double)x):0;};
 for(int r=0;r<q;r++){
  a[r]=(-v[r]+q-1)/q;if(-v[r]+q-1<0)a[r]=-v[r]/q;
  int s=int((v[r]%q+q)%q);assert(pos[s]<0);pos[s]=r;
 }
 z[0]=2+a[q-1]-a[0];for(int r=1;r<q;r++)z[r]=1+a[r-1]-a[r];
 assert(std::accumulate(z.begin(),z.end(),0LL)==q+1);
 long double now=0,total=0;for(ll x:z)now+=f(x);
 for(int u=0;u<q;u++){
  total+=now;int r=pos[u],s=(r+1)%q;
  now-=f(z[r])+f(z[s]);--z[r];++z[s];now+=f(z[r])+f(z[s]);
 }
 return total/((long double)q*q);
}
std::vector<std::vector<ll>> gray_blocks(int q){
 std::vector<ll>w(q);for(int r=0;r<q;r++)w[r]=1LL*r*(q+1);
 ll c=1LL*q*(q-1);std::vector<std::vector<ll>>blocks;
 while(c>std::pow(double(q),1.35)){
  ll H=(c+1)/2;std::vector<ll>b,out;for(ll g=H;g<H+q;g++)if(g<w[g%q])b.push_back(g);
  int cap=1;while(cap<int(b.size()))cap*=2;
  for(int i=0;i<cap;i++){int x=i^(i>>1),r=0;for(int j=1;j<cap;j*=2){r=2*r+(x&1);x/=2;}if(r<int(b.size()))out.push_back(b[r]);}
  for(ll g:out){assert(2*g>=w[(2*g)%q]&&3*g>=w[(3*g)%q]);auto t=w;for(int r=0;r<q;r++)t[r]=std::min(w[r],g+w[(r-g%q+q)%q]);w.swap(t);}
  blocks.push_back(out);ll nc=*std::max_element(w.begin(),w.end())-q+1;assert(nc<=H);c=nc;
 }
 return blocks;
}
std::pair<long double,long double> block(std::vector<ll>&v,const std::vector<ll>&word){
 int q=v.size();std::vector<ll>out(q);long double before=entropy_bank(v);ll W=0;
 for(ll g:word){out=v;std::vector<bool>used(q);for(int r=0;r<q;r++){ll t=(r+g)/q;int s=(r+g)%q;ll right=v[s]+q*t;if(v[r]>right){assert(!used[r]&&!used[s]);used[r]=used[s]=true;out[r]=right;out[s]=v[r]-q*t;W++;}}v.swap(out);}
 return {(long double)W/q,before-entropy_bank(v)};
}
int main(int argc,char**argv){
 int top=argc>1?std::stoi(argv[1]):4096,trials=argc>2?std::stoi(argv[2]):300;std::mt19937 rng(2026101784);
 for(int q=16;q<=top;q*=2){
  auto blocks=gray_blocks(q);long double maxfee=0,maxresidual=0,minpositive=1e30L;int at=-1;long double bestfee=0,bestdrop=0;
  for(int tr=0;tr<trials;tr++){
   std::vector<int>z(q);std::vector<ll>a(q),v(q);
   if(tr==0)z[0]=q;
   else if(tr==1){for(int r=q/2;r<q;r++)z[r]=2;}
   else if(tr==2){for(int r=0;r<q;r++)z[r]=1;z[1]=z[2]=0;z[3]=z[4]=2;}
   else{
    int support=1+rng()%std::min(q,30);std::vector<int>sites(support);for(int&i:sites)i=rng()%q;
    for(int i=0;i<q;i++)z[sites[rng()%support]]++;
   }
   for(int r=1;r<q;r++)a[r]=a[r-1]+1-z[r];
   std::vector<int>sigma(q),indegree(q),ready;
   for(int r=0;r<q;r++){indegree[r]=(z[r]==0);if(!indegree[r])ready.push_back(r);}
   for(int label=0;label<q;label++){
    assert(!ready.empty());int pick=(tr<3?std::min_element(ready.begin(),ready.end())-ready.begin():rng()%ready.size());
    int r=ready[pick];ready[pick]=ready.back();ready.pop_back();sigma[r]=label;
    int next=(r+1)%q;if(indegree[next]){indegree[next]=0;ready.push_back(next);}
   }
   for(int r=0;r<q;r++)v[r]=sigma[r]-q*a[r];
   for(int j=0;j<int(blocks.size());j++){
    auto [f,d]=block(v,blocks[j]);assert(d>-1e-9L);maxfee=std::max(maxfee,f);
    long double residual=std::max(0.L,f-1)*std::max(0.L,f-1)/(std::log((long double)q)*std::max(d,1e-15L));
    if(residual>maxresidual){maxresidual=residual;at=j;bestfee=f;bestdrop=d;}
    if(f>1)minpositive=std::min(minpositive,d);
   }
  }
  std::cout<<"q="<<q<<" trials="<<trials<<" blocks="<<blocks.size()<<" max_block_fee="<<double(maxfee)<<" max_(fee-1)^2_over_logqdrop="<<double(maxresidual)<<" at_block="<<at<<" fee="<<double(bestfee)<<" drop="<<double(bestdrop)<<" min_drop_when_fee_gt1="<<double(minpositive)<<std::endl;
 }
}
