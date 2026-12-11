#include <algorithm>
#include <cassert>
#include <cstdint>
#include <functional>
#include <iostream>
#include <queue>
#include <vector>
using namespace std;

int main(){
    int n,q,K,p;cin>>n>>q>>K>>p;
    vector<int> gaps(p);for(auto &h:gaps)cin>>h;
    assert(K*q<n);sort(gaps.begin(),gaps.end());
    vector<int> indegree(n),rank(n,-1);
    for(int i=0;i<n;i++){
        indegree[i]=upper_bound(gaps.begin(),gaps.end(),i)-gaps.begin();
        if(i%q==0 && i/q<K)indegree[i]++;
    }
    priority_queue<int,vector<int>,greater<int>> ready;
    for(int i=0;i<n;i++)if(!indegree[i])ready.push(i);
    int next=0;
    while(!ready.empty()){
        int i=ready.top();ready.pop();rank[i]=next++;
        for(int h:gaps){if(i+h>=n)break;if(--indegree[i+h]==0)ready.push(i+h);}
        if(i%q==0 && 1<=i/q && i/q<=K){int j=i-q;if(--indegree[j]==0)ready.push(j);}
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
        return pair<long long,int>(moves,watched);
    };
    long long prefix_moves=0;
    for(auto it=gaps.rbegin();it!=gaps.rend();it++)prefix_moves+=pass(*it).first;
    assert(prefix_moves==0);
    auto target=pass(q);assert(target.second==K);assert(target.first>=1LL*K*(K+1)/2);
    cout<<n<<" "<<q<<" "<<K<<" "<<p<<" "<<prefix_moves<<" "<<target.first<<" "<<target.second<<" "<<hash<<"\n";
}
