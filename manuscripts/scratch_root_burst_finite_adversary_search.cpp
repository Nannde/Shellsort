#include <algorithm>
#include <cassert>
#include <cmath>
#include <iostream>
#include <numeric>
#include <random>
#include <vector>
using namespace std;
using ll=long long;

struct Cost {ll W,C;vector<ll> pass;};
Cost evaluate(const vector<int>& original,const vector<int>& Q,bool details=false) {
    vector<int> x=original;ll W=0,C=0;vector<ll> perpass;
    for(int q:Q) {
        ll w=0;
        for(int i=q;i<int(x.size());i++) {
            int value=x[i],j=i;
            while(j>=q) {
                C++;
                if(x[j-q]<=value)break;
                x[j]=x[j-q];j-=q;w++;
            }
            x[j]=value;
        }
        W+=w;if(details)perpass.push_back(w);
    }
    for(int i=0;i<int(x.size());i++)assert(x[i]==i);
    return {W,C,perpass};
}

int main() {
    int n,count,seeds,iterations;cin>>n>>count>>seeds>>iterations;
    vector<int> Q(count);for(auto& q:Q)cin>>q;
    ll B=0;for(int q:Q)B+=n-q;
    for(int seed=0;seed<seeds;seed++) {
        mt19937_64 rng(334061+1000003ULL*n+seed);
        vector<int> x(n);iota(x.begin(),x.end(),0);
        if(seed%4==0)shuffle(x.begin(),x.end(),rng);
        else if(seed%4==1) {
            int d=1;while(d*d<n)d*=2;
            stable_sort(x.begin(),x.end(),[&](int a,int b){return a%d<b%d;});
            vector<int> rank(n);for(int r=0;r<n;r++)rank[x[r]]=r;x=rank;
        } else if(seed%4==2)reverse(x.begin(),x.end());
        else {
            vector<int> order;for(int parity=0;parity<2;parity++)
                for(int i=parity;i<n;i+=2)order.push_back(i);
            x=order;
        }
        auto current=evaluate(x,Q);vector<int> best=x;Cost bestcost=current;
        ll initialW=current.W,initialC=current.C;int accepted=0,improvements=0;
        for(int iteration=0;iteration<iterations;iteration++) {
            vector<int> trial=x;
            int a=rng()%n,b=rng()%n;if(a>b)swap(a,b);
            if(rng()%12==0)reverse(trial.begin()+a,trial.begin()+b+1);
            else if(rng()%16==0&&b>a)rotate(trial.begin()+a,trial.begin()+a+1,trial.begin()+b+1);
            else swap(trial[a],trial[b]);
            auto next=evaluate(trial,Q);
            double fraction=double(iteration)/iterations;
            double temperature=max(.25,n*.025*pow(1-fraction,3));
            ll delta=next.C-current.C;
            double draw=double(rng()>>11)*(1.0/9007199254740992.0);
            if(delta>=0||draw<exp(double(delta)/temperature)) {
                x=move(trial);current=next;accepted++;
            }
            if(next.C>bestcost.C) {best=move(trial);if(best.empty())best=x;
                bestcost=next;improvements++;}
        }
        auto final=evaluate(best,Q,true);assert(final.C==bestcost.C);
        cout<<"{\"n\":"<<n<<",\"seed\":"<<seed
            <<",\"evaluations\":"<<iterations+2<<",\"accepted\":"<<accepted
            <<",\"improvements\":"<<improvements<<",\"initialW\":"<<initialW
            <<",\"initialC\":"<<initialC<<",\"W\":"<<final.W
            <<",\"C\":"<<final.C<<",\"B\":"<<B<<",\"original\":[";
        for(int i=0;i<n;i++){if(i)cout<<",";cout<<best[i];}
        cout<<"],\"passMoves\":[";
        for(int j=0;j<count;j++){if(j)cout<<",";cout<<final.pass[j];}
        cout<<"]}"<<endl;
    }
}
