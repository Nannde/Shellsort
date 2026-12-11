#include <algorithm>
#include <cassert>
#include <cstdint>
#include <functional>
#include <iostream>
#include <queue>
#include <vector>
using namespace std;
int main(){
    int n,q,K,p,mode,d;cin>>n>>q>>K>>p>>mode>>d;
    vector<int> gaps(p);for(int &h:gaps)cin>>h;sort(gaps.begin(),gaps.end());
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
    for(int k=0;k<K;k++)assert(rank[k*q]>rank[(k+1)*q]);
    uint64_t hash=1469598103934665603ULL;
    for(int a:rank){hash^=uint64_t(a);hash*=1099511628211ULL;}
    auto pass=[&](int h){
        long long moves=0;int watched=-1;
        for(int end=h;end<n;end++){
            int j=end,count=0;
            while(j>=h && rank[j-h]>rank[j]){swap(rank[j-h],rank[j]);j-=h;moves++;count++;}
            if(h==q && end==K*q)watched=count;
        }
        return pair<long long,int>{moves,watched};
    };
    long long prefix_moves=0;
    for(auto it=gaps.rbegin();it!=gaps.rend();it++)prefix_moves+=pass(*it).first;
    assert(prefix_moves==0);
    vector<int> before(n),after(n),chain;
    for(int i=0;i<n;i++)before[rank[i]]=i;
    for(int k=0;k<=K;k++)chain.push_back(rank[k*q]);
    auto target=pass(q);assert(target.second==K);
    for(int i=0;i<n;i++)after[rank[i]]=i;
    long long F=0,G=0,D=0,birth=0,near=0,moved=0;
    for(int a=0;a<n;a++){
        long long u=before[a],v=after[a];F+=abs(u-a);G+=abs(v-a);D+=abs(v-u);
        long long numerator=abs(v-a)+abs(v-u)-abs(u-a);assert(numerator>=0 && numerator%2==0);
        birth+=numerator/2;
        if(v<u)near+=max(0LL,min(u,1LL*a)-max(v,1LL*a-q));
        if(v>u)near+=max(0LL,min(v,1LL*a+q)-max(u,1LL*a));
        moved+=v!=u;
    }
    long long T=D/q-target.first,far=birth-near;
    assert(D%q==0 && F>=G && D==F-G+2*birth && 0<=T && T<=target.first);
    assert(near<=q*moved && moved<=min(n,2*(n-q)) && far>=0);
    cout<<mode<<" "<<prefix_moves<<" "<<target.first<<" "<<target.second<<" "<<hash<<" "
        <<F<<" "<<G<<" "<<D<<" "<<birth<<" "<<near<<" "<<far<<" "<<T<<" "<<moved<<"\n";
    for(int a:chain)cout<<a<<" ";cout<<"\n";
}
