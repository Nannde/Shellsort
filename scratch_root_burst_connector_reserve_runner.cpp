#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
using ll=long long;

ll merge_count(vector<int>& a, vector<int>& tmp, int lo, int hi) {
    if (hi-lo<2) return 0;
    int mid=(lo+hi)/2;
    ll count=merge_count(a,tmp,lo,mid)+merge_count(a,tmp,mid,hi);
    int i=lo,j=mid,k=lo;
    while(i<mid || j<hi) {
        if(j==hi || (i<mid && a[i]<a[j])) tmp[k++]=a[i++];
        else {tmp[k++]=a[j++];count+=mid-i;}
    }
    copy(tmp.begin()+lo,tmp.begin()+hi,a.begin()+lo);
    return count;
}

ll inversions(const vector<int>& x) {
    vector<int> a=x,tmp(x.size());
    return merge_count(a,tmp,0,(int)a.size());
}

int main() {
    int n,k,p;
    cin>>n>>k>>p;
    assert(n>=2*k*k && k>=2);
    vector<int> word(p);
    for(int& q:word) {cin>>q;assert(q>0 && q<n);}
    int base=n/k*k;
    vector<ll> raw(base);
    for(int i=0;i<base;i++) raw[i]=(ll)k*(i/k)-(ll)(k-1)*(i%k);
    vector<int> order(base),x(n);
    iota(order.begin(),order.end(),0);
    sort(order.begin(),order.end(),[&](int a,int b){return raw[a]<raw[b];});
    for(int i=0;i<base;i++) x[order[i]]=i;
    for(int i=base;i<n;i++) x[i]=i;
    for(int g:{k,k+1}) for(int i=0;i+g<n;i++) assert(x[i]<x[i+g]);
    ll initial=inversions(x),previous=initial,W=0,C=0,B=0;
    vector<ll> ws,cs,drops,remaining;
    vector<int> outside;
    for(int q:word) {
        bool semigroup=q/k>=q%k;
        if(q>=k && !semigroup) outside.push_back(q);
        ll w=0,records=0;
        vector<int> a,tmp;
        for(int r=0;r<q;r++) {
            a.clear();int minimum=n;
            for(int i=r;i<n;i+=q) {
                if(i!=r && x[i]<minimum) records++;
                minimum=min(minimum,x[i]);
                a.push_back(x[i]);
            }
            tmp.resize(a.size());
            w+=merge_count(a,tmp,0,(int)a.size());
            int j=0;
            for(int i=r;i<n;i+=q) x[i]=a[j++];
        }
        ll after=inversions(x),drop=previous-after;
        assert(drop>=w && drop<=(2LL*q-1)*w);
        if(semigroup) assert(w==0 && drop==0);
        for(int g:{k,k+1}) for(int i=0;i+g<n;i++) assert(x[i]<x[i+g]);
        ll c=w+n-q-records;
        assert(c>=w && c>=n-q);
        W+=w;C+=c;B+=n-q;
        ws.push_back(w);cs.push_back(c);drops.push_back(drop);remaining.push_back(after);
        previous=after;
    }
    assert(previous==0 && is_sorted(x.begin(),x.end()));
    cout<<"{\"n\":"<<n<<",\"k\":"<<k<<",\"initialInversions\":"<<initial
        <<",\"W\":"<<W<<",\"C\":"<<C<<",\"B\":"<<B;
    auto emit=[&](const char* name,const auto& values) {
        cout<<",\""<<name<<"\":[";
        for(size_t j=0;j<values.size();j++) {if(j)cout<<",";cout<<values[j];}
        cout<<"]";
    };
    emit("passMoves",ws);emit("passComparisons",cs);emit("inversionDrops",drops);
    emit("remainingInversions",remaining);emit("outsideSemigroupAboveAnchor",outside);
    cout<<"}\n";
}
