#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
using ll = long long;

ll chain_sort(vector<int>& a, vector<int>& tmp, int lo, int hi) {
    if (hi-lo < 2) return 0;
    int mid=(lo+hi)/2;
    ll w=chain_sort(a,tmp,lo,mid)+chain_sort(a,tmp,mid,hi);
    int i=lo,j=mid,k=lo;
    while (i<mid || j<hi) {
        if (j==hi || (i<mid && a[i]<a[j])) tmp[k++]=a[i++];
        else { tmp[k++]=a[j++]; w+=mid-i; }
    }
    copy(tmp.begin()+lo,tmp.begin()+hi,a.begin()+lo);
    return w;
}

int main() {
    int n,m,d,r;
    cin>>n>>m>>d>>r;
    vector<int> qs(r);
    for (int& q:qs) cin>>q;
    vector<int> order(d),pi(d),v(d);
    iota(order.begin(),order.end(),0);
    sort(order.begin(),order.end(),[&](int a,int b) {
        int ha=min(a,d-1-a),hb=min(b,d-1-b);
        return ha!=hb ? ha>hb : a<b;
    });
    for (int a=0;a<d;a++) pi[order[a]]=a;
    ll hs=0;
    for (int a=0;a<d;a++) hs+=min(a,d-1-a);
    int V=0;
    for (int a=0;a<d;a++) {
        v[a]=m*min(a,d-1-a)+pi[a]-a-(m/d)*hs;
        V=max(V,abs(v[a]));
    }
    vector<pair<int,int>> keys(n);
    for (int i=0;i<n;i++) keys[i]={i+v[i%d],i};
    sort(keys.begin(),keys.end());
    vector<int> x(n),rawkey(n);
    for (int a=0;a<n;a++) { x[keys[a].second]=a; rawkey[a]=keys[a].first; }
    vector<int> pos(n),initial(n),old(n),up(n),down(n),heights(m);
    vector<ll> E0(n+1),Eold(n+1),Enow(n+1),sumD(n+1);
    auto positions_energy=[&](vector<ll>& energy) {
        for(int i=0;i<n;i++) {
            pos[x[i]]=i;
            assert(abs(rawkey[x[i]]-i)<=V);
            if(i+m<n) assert(x[i]<x[i+m]);
            if(i+d<n) assert(x[i]<x[i+d]);
        }
        fill(heights.begin(),heights.end(),0);
        energy[0]=0;
        for(int a=0;a<n;a++) {
            int& h=heights[pos[a]%m];
            assert(h==pos[a]/m);
            energy[a+1]=energy[a]+2*h+1;
            ++h;
        }
    };
    auto pass=[&](int q) {
        ll w=0;
        vector<int> a,tmp;
        for(int s=0;s<min(q,n);s++) {
            a.clear();
            for(int i=s;i<n;i+=q) a.push_back(x[i]);
            tmp.resize(a.size());
            w+=chain_sort(a,tmp,0,a.size());
            int j=0;
            for(int i=s;i<n;i+=q) x[i]=a[j++];
        }
        return w;
    };
    positions_energy(E0); initial=pos;
    // A paid, chronological older prefix. The analytic result also allows
    // every other old gap with residue 0,+1,-1, when it is at least m-1.
    for(int q:{2*m-1,3*m/2,m+1,m,m-1}) assert(pass(q)==0);
    positions_energy(Eold);
    assert(Eold==E0);
    ll W=0,temporal=0;
    bool midpoint=false;
    for(int q:qs) {
        if(!midpoint && q<3*m/4) {
            assert(pass(3*m/4)==0);
            midpoint=true;
        }
        old=pos;
        ll w=pass(q);
        positions_energy(Enow);
        ll tv=0,Dprev=0;
        for(int a=0;a<n;a++) {
            int dk=pos[a]/m-old[a]/m;
            if(dk>0) up[a]+=dk; else down[a]-=dk;
            ll D=Eold[a+1]-Enow[a+1];
            assert(D>=0);
            assert(D-Dprev==-2*dk);
            tv+=abs(D-Dprev); Dprev=D;
            sumD[a+1]+=D;
        }
        assert(Dprev==0);
        assert(w<=n+tv);
        assert(m*tv<=4LL*q*w+2LL*m*n);
        W+=w; temporal+=tv; Eold=Enow;
    }
    assert(pass(m/2)==0);
    ll net=0,occupation=0,netrow=0;
    for(int a=0;a<n;a++) {
        assert(sumD[a+1]==E0[a+1]-Enow[a+1]);
        net+=abs(sumD[a+1]-sumD[a]);
        netrow+=abs(pos[a]/m-initial[a]/m);
        occupation+=min(up[a],down[a]);
        assert(up[a]-down[a]==pos[a]/m-initial[a]/m);
        assert(abs(pos[a]-initial[a])<=2*V);
    }
    assert(net==2*netrow);
    assert(temporal==net+4*occupation);
    assert(net<=n*(ll(d)+2));
    cout<<"{\"n\":"<<n<<",\"m\":"<<m<<",\"d\":"<<d
        <<",\"r\":"<<r<<",\"V\":"<<V<<",\"W\":"<<W
        <<",\"temporalTV\":"<<temporal<<",\"netTV\":"<<net
        <<",\"occupation\":"<<occupation<<"}\n";
}
