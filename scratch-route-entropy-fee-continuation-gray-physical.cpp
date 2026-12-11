#define main gray_reference_main
#include "scratch-route-global-word-continuation-marker.cpp"
#undef main

std::vector<ll> physical_gray_word(int q,std::vector<int>*ends=nullptr,bool compressed=false){
 assert(q>0&&(q&(q-1))==0);
 std::vector<ll>w(q),word;for(int r=0;r<q;r++)w[r]=1LL*r*(q+1);
 ll c=1LL*q*(q-1);int bits=0;while((1<<bits)<q)bits++;
 while(c>std::pow(double(q),1.35)){
  ll H=(c+1)/2;std::vector<ll>batch;
  std::vector<ll>basis;for(ll g=H;g<H+q;g++)if(g<w[g%q])basis.push_back(g);
  int cap=1,cbits=0;while(cap<int(basis.size())){cap*=2;cbits++;}
  int extent=compressed?cap:q,nbits=compressed?cbits:bits;
  for(int i=0;i<extent;i++){
   int x=i^(i>>1),r=0;
   for(int j=0;j<nbits;j++){r=2*r+(x&1);x>>=1;}
   if(compressed){if(r<int(basis.size()))batch.push_back(basis[r]);}
   else {ll g=H+r;if(g<w[g%q])batch.push_back(g);}
  }
  for(ll g:batch){
   assert(2*g>=w[(2*g)%q]&&3*g>=w[(3*g)%q]);
   auto t=w;for(int r=0;r<q;r++)t[r]=std::min(w[r],g+w[(r-g%q+q)%q]);
   w.swap(t);word.push_back(g);
  }
  ll nc=*std::max_element(w.begin(),w.end())-q+1;assert(nc<=H);c=nc;
  if(ends)ends->push_back(word.size());
 }
 return word;
}

long double last_mass_residual=0;
std::pair<int,int> marked_batch_stats(std::vector<int>z,const std::vector<ll>&word,const std::vector<int>&ends){
 int q=z.size();std::vector<ll>a(q),e(q),u(q),out(q);
 for(int r=1;r<q;r++)a[r]=a[r-1]+1-z[r];
 std::vector<int>pos,fees,stagefees;std::vector<ll>mass;
 for(int r=0;r<q;r++)if(z[r]){pos.push_back(r);fees.push_back(0);stagefees.push_back(0);mass.push_back(z[r]);}
 int batch=0,maxbatch=0;
 for(int k=0;k<int(word.size());k++){
  ll g=word[k],t=g/q;int s=g%q;
  for(int r=0;r<q;r++){e[r]=a[r]-a[(r-s+q)%q]-t-(r<s);u[r]=std::max(0LL,e[r]);}
  for(int j=0;j<int(pos.size());j++){
   int r=pos[j];bool left=e[r]>=0,right=e[(r+s)%q]>0;assert(!(left&&right));
   fees[j]+=left;stagefees[j]+=left;pos[j]=(r-s*left+s*right+q)%q;
  }
  for(int r=0;r<q;r++)out[r]=a[r]-u[r]+u[(r+s)%q];a.swap(out);
  if(k+1==ends[batch]){
   maxbatch=std::max(maxbatch,*std::max_element(stagefees.begin(),stagefees.end()));
   for(int j=0;j<int(pos.size());j++){
    int r=pos[j];ll after=(r==0?2+a[q-1]-a[0]:1+a[r-1]-a[r]);assert(after>0);
    long double residual=stagefees[j]-std::log2((long double)after/mass[j]);
    last_mass_residual=std::max(last_mass_residual,residual);mass[j]=after;
   }
   std::fill(stagefees.begin(),stagefees.end(),0);batch++;
  }
 }
 return {*std::max_element(fees.begin(),fees.end()),maxbatch};
}

int main(int argc,char**argv){
 int top=argc>1?std::stoi(argv[1]):1024,trials=argc>2?std::stoi(argv[2]):100;
 std::mt19937 rng(2026101799);
 for(int q=16;q<=top;q*=2){
  std::vector<std::vector<int>>states;
  for(int tt=0;tt<trials;tt++){
   std::vector<int>z(q),sites(q);std::iota(sites.begin(),sites.end(),0);
   if(tt==1){for(int r=0;r<q;r++)z[r]=(r<q/2?0:2);++z[q-1];}
   else if(tt==2){for(int r=0;r<q;r++)z[r]=1;z[1]=z[2]=0;z[3]=z[4]=2;++z[0];}
   else{
    std::shuffle(sites.begin(),sites.end(),rng);int k=tt==0?1:2+rng()%std::min(q-1,24);
    for(int i=0;i<=q;i++)z[sites[rng()%k]]++;
   }
   states.push_back(z);
  }
  std::vector<ll>v(q);for(int r=0;r<q;r++)v[r]=-1LL*(q-1)*r;
  for(std::string mode:{"hole-gray","physical-gray"}){
   std::vector<int>ends;auto word=physical_gray_word(q,&ends,mode=="hole-gray");
   if(mode=="hole-gray")assert(word==build(q,"gray"));
   int best=0,at=-1,maxbatch=0;last_mass_residual=0;
   for(int i=0;i<int(states.size());i++){auto [f,b]=marked_batch_stats(states[i],word,ends);if(f>best){best=f;at=i;}maxbatch=std::max(maxbatch,b);}
   std::cout<<"q="<<q<<" mode="<<mode<<" P="<<word.size()<<" batches="<<ends.size()<<" canonical_rho="<<double(fee(v,word))/q<<" maxmarker="<<best<<" max_per_batch="<<maxbatch<<" mass_amortized_residual="<<double(last_mass_residual)<<" trial="<<at<<std::endl;
  }
 }
}
