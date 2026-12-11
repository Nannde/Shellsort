#include <algorithm>
#include <cmath>
#include <iostream>
#include <numeric>
#include <random>
#include <vector>
using namespace std;
using ll=long long;

ll fee(const vector<int>& x,const vector<int>& word){
    vector<int>a=x;ll W=0;
    for(int g:word)for(int i=g;i<(int)a.size();++i){
        int z=a[i],j=i;
        while(j>=g&&a[j-g]>z){a[j]=a[j-g];j-=g;++W;}
        a[j]=z;
    }
    return W;
}

vector<int> gaps(int n,int mode){
    vector<pair<int,pair<int,int>>> nodes;
    for(ll a=1,i=0;a<n;a*=2,++i)
        for(ll b=a,j=0;b<n;b*=3,++j)nodes.push_back({(int)b,{(int)i,(int)j}});
    if(mode==0)sort(nodes.begin(),nodes.end(),[](auto a,auto b){return a.first>b.first;});
    if(mode==1)sort(nodes.begin(),nodes.end(),[](auto a,auto b){return a.second>b.second;});
    if(mode==2)sort(nodes.begin(),nodes.end(),[](auto a,auto b){
        return make_pair(a.second.second,a.second.first)>make_pair(b.second.second,b.second.first);});
    vector<int>w;for(auto node:nodes)w.push_back(node.first);return w;
}

int main(){
    mt19937_64 rng(20261016);
    for(int n:{32,64,128,256,512,1024})for(int mode=0;mode<3;++mode){
        auto w=gaps(n,mode);vector<int>bestx(n);iota(bestx.begin(),bestx.end(),0);ll best=0;
        int bits=0;while((1<<bits)<n)++bits;
        for(int variant=0;variant<3;++variant){
            vector<int>x(n);
            for(int i=0;i<n;++i){int rev=0;for(int j=0;j<bits;++j)rev=(rev<<1)|((i>>j)&1);
                x[i]=variant==0?n-1-i:variant==1?rev:n-1-rev;}
            ll v=fee(x,w);if(v>best){best=v;bestx=x;}
        }
        for(int multiplier=1;multiplier<n;multiplier+=2){
            vector<int>x(n);for(int i=0;i<n;++i)x[i]=(multiplier*i)%n;
            ll v=fee(x,w);if(v>best){best=v;bestx=x;}
        }
        int trials=n<=256?20000:6000;
        vector<int>x=bestx;ll cur=best;
        for(int t=0;t<trials;++t){
            if(t%2000==0){x=bestx;cur=best;}
            int a=rng()%n,b=rng()%n;swap(x[a],x[b]);ll v=fee(x,w);
            double temperature=0.2+1.8*(double)(t%2000)/2000;
            if(v>=cur || (double)(rng()%1000000)/1000000<exp((double)(v-cur)/temperature))cur=v;
            else swap(x[a],x[b]);
            if(cur>best){best=cur;bestx=x;}
        }
        cout<<"n="<<n<<" mode="<<mode<<" passes="<<w.size()<<" best="<<best
            <<" ratioNln="<<(double)best/(n*log(n))<<" ratioNln2="<<(double)best/(n*log(n)*log(n))<<"\n"<<flush;
    }
}
