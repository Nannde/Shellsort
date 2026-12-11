#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
using ll=long long;

ll mergeinv(vector<int>& a,vector<int>& tmp,int lo,int hi) {
    if(hi-lo<2) return 0;
    int mid=(lo+hi)/2;
    ll w=mergeinv(a,tmp,lo,mid)+mergeinv(a,tmp,mid,hi);
    int i=lo,j=mid,k=lo;
    while(i<mid||j<hi) {
        if(j==hi||(i<mid&&a[i]<a[j])) tmp[k++]=a[i++];
        else {tmp[k++]=a[j++]; w+=mid-i;}
    }
    copy(tmp.begin()+lo,tmp.begin()+hi,a.begin()+lo);
    return w;
}

int main() {
    int n,p,cases;
    cin>>n>>p>>cases;
    vector<int> gaps(p);
    for(int& q:gaps) cin>>q;
    for(int c=0;c<cases;c++) {
        vector<ll> raw(n);
        for(ll& v:raw) cin>>v;
        vector<int> order(n),x(n);
        iota(order.begin(),order.end(),0);
        sort(order.begin(),order.end(),[&](int i,int j) {
            return raw[i]!=raw[j]?raw[i]<raw[j]:i<j;
        });
        for(int a=0;a<n;a++) x[order[a]]=a;
        ll W=0,C=0,B=0;
        vector<ll> passw;
        for(int q:gaps) {
            assert(q>0&&q<n);
            ll w=0,records=0;
            vector<int> a,tmp;
            for(int s=0;s<q;s++) {
                a.clear();
                int minimum=n;
                for(int i=s;i<n;i+=q) {
                    if(i!=s&&x[i]<minimum) records++;
                    minimum=min(minimum,x[i]);
                    a.push_back(x[i]);
                }
                tmp.resize(a.size());
                w+=mergeinv(a,tmp,0,a.size());
                int j=0;
                for(int i=s;i<n;i+=q) x[i]=a[j++];
            }
            ll comparisons=w+n-q-records;
            assert(comparisons>=w&&comparisons>=n-q);
            W+=w; C+=comparisons; B+=n-q; passw.push_back(w);
        }
        for(int i=0;i<n;i++) assert(x[i]==i);
        assert(C<=W+B);
        cout<<"{\"case\":"<<c<<",\"W\":"<<W<<",\"C\":"<<C
            <<",\"B\":"<<B<<",\"passMoves\":[";
        for(int j=0;j<p;j++) {if(j) cout<<","; cout<<passw[j];}
        cout<<"]}\n";
    }
}
