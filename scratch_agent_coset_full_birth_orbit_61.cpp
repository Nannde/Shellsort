#include <algorithm>
#include <cassert>
#include <cstdint>
#include <functional>
#include <iostream>
#include <map>
#include <queue>
#include <vector>
using namespace std;
struct Stats{
    long long passes=0,paid=0,moves=0,Fdrop=0,birth=0,near=0,far=0,T=0;
    long double normalized_birth=0,normalized_near=0,normalized_far=0,normalized_depletion=0;
};
int main(){
    int n,q,K,mode,d,count;cin>>n>>q>>K>>mode>>d>>count;
    vector<int> word(count),gaps;for(int &h:word){cin>>h;if(h>q)gaps.push_back(h);}
    sort(gaps.begin(),gaps.end());
    vector<int> indegree(n),rank(n,-1);
    for(int i=0;i<n;i++){
        indegree[i]=upper_bound(gaps.begin(),gaps.end(),i)-gaps.begin();
        if(i%q==0 && i/q<K)indegree[i]++;
    }
    auto key=[&](int i)->long long{
        if(mode==0)return i;
        if(mode==1)return -i;
        if(mode==2)return 1LL*(i%d)*n+i;
        return -1LL*(i%d)*n+i;
    };
    using Item=pair<long long,int>;
    priority_queue<Item,vector<Item>,greater<Item>> ready;
    for(int i=0;i<n;i++)if(!indegree[i])ready.push({key(i),i});
    int next=0;
    while(!ready.empty()){
        int i=ready.top().second;ready.pop();rank[i]=next++;
        for(int h:gaps){if(i+h>=n)break;if(--indegree[i+h]==0)ready.push({key(i+h),i+h});}
        if(i%q==0 && 1<=i/q && i/q<=K){int j=i-q;if(--indegree[j]==0)ready.push({key(j),j});}
    }
    assert(next==n);
    uint64_t hash=1469598103934665603ULL;
    for(int a:rank){hash^=uint64_t(a);hash*=1099511628211ULL;}
    vector<int> before(n),after(n),oldrank(n);
    long long Fcurrent=0;for(int i=0;i<n;i++)Fcurrent+=abs(rank[i]-i);
    long long initialF=Fcurrent,totalW=0,totalT=0;
    long double totalBirth=0,totalNear=0,totalFar=0,totalDepletion=0;
    int currentBand=0;Stats band;bool targetSeen=false;
    auto emit=[&](){
        if(!currentBand)return;
        cout.precision(18);
        cout<<"BAND "<<currentBand<<" "<<band.passes<<" "<<band.paid<<" "<<band.moves<<" "
            <<band.Fdrop<<" "<<band.birth<<" "<<band.near<<" "<<band.far<<" "<<band.T<<" "
            <<band.normalized_depletion<<" "<<band.normalized_birth<<" "<<band.normalized_near<<" "<<band.normalized_far<<" "<<Fcurrent<<endl;
    };
    for(int h:word){
        int M=1;while(M<=h)M*=2;
        if(M!=currentBand){emit();currentBand=M;band=Stats();}
        band.passes++;oldrank=rank;
        long long w=0;int watched=-1;
        for(int end=h;end<n;end++){
            int j=end,moved=0;
            while(j>=h && rank[j-h]>rank[j]){swap(rank[j-h],rank[j]);j-=h;w++;moved++;}
            if(h==q && end==K*q)watched=moved;
        }
        if(h>q)assert(w==0);
        if(h==q){assert(watched==K);targetSeen=true;}
        if(!w)continue;
        for(int i=0;i<n;i++){before[oldrank[i]]=i;after[rank[i]]=i;}
        long long F=0,G=0,D=0,birth=0,near=0,movedTokens=0;
        for(int a=0;a<n;a++){
            long long u=before[a],v=after[a];F+=abs(u-a);G+=abs(v-a);D+=abs(v-u);
            long long z=abs(v-a)+abs(v-u)-abs(u-a);assert(z>=0 && z%2==0);birth+=z/2;
            if(v<u)near+=max(0LL,min(u,1LL*a)-max(v,1LL*a-h));
            if(v>u)near+=max(0LL,min(v,1LL*a+h)-max(u,1LL*a));
            movedTokens+=v!=u;
        }
        long long T=D/h-w,far=birth-near;
        assert(F==Fcurrent && F>=G && D%h==0 && D==F-G+2*birth);
        assert(0<=T && T<=w && far>=0 && near<=1LL*h*min(n,2*(n-h)));
        Fcurrent=G;
        band.paid++;band.moves+=w;band.Fdrop+=F-G;band.birth+=birth;band.near+=near;band.far+=far;band.T+=T;
        band.normalized_depletion+=((long double)(F-G))/h;
        band.normalized_birth+=((long double)birth)/h;
        band.normalized_near+=((long double)near)/h;
        band.normalized_far+=((long double)far)/h;
        totalW+=w;totalT+=T;totalBirth+=((long double)birth)/h;totalNear+=((long double)near)/h;
        totalFar+=((long double)far)/h;totalDepletion+=((long double)(F-G))/h;
        cout.precision(18);
        cout<<"PASS "<<h<<" "<<w<<" "<<F-G<<" "<<birth<<" "<<near<<" "<<far<<" "<<T<<" "<<G<<endl;
    }
    emit();assert(targetSeen && Fcurrent==0);
    for(int i=0;i<n;i++)assert(rank[i]==i);
    long double ledger=totalDepletion+2*totalBirth-totalT;
    assert(abs(ledger-totalW)<1e-6L*max(1LL,totalW));
    cout.precision(18);
    cout<<"TOTAL "<<mode<<" "<<hash<<" "<<initialF<<" "<<totalW<<" "<<totalT<<" "
        <<totalDepletion<<" "<<totalBirth<<" "<<totalNear<<" "<<totalFar<<endl;
}
