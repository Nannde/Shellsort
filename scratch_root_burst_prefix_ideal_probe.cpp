#include <algorithm>
#include <cassert>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
using ll=long long;

int main() {
    int n,p; cin>>n>>p;
    vector<int> gaps(p);
    for(int& q:gaps) cin>>q;
    // Before each target, form an ordinary semigroup principal low ideal.
    // All earlier gaps are retained simultaneously, no fresh maxima spliced.
    for(int target=0;target<p;target++) {
        int q=gaps[target];
        vector<unsigned char> reach(n);
        reach[0]=1;
        for(int s=1;s<n;s++) {
            for(int j=0;j<target;j++) {
                int g=gaps[j];
                if(s>=g&&reach[s-g]) {reach[s]=1;break;}
            }
        }
        // For length l, reverse reach[0,l) so reachable sites are low keys.
        // At q-insertion, inv is updated by each new first chain site.
        vector<int> zeros(q);
        ll inv=0,best=0; int bestlen=0;
        for(int s=0;s<n;s++) {
            if(reach[s]) zeros[s%q]++;
            else inv+=zeros[s%q];
            int l=s+1;
            ll tiled=inv*(n/l);
            if(tiled>best) {best=tiled;bestlen=l;}
        }
        // Materialize the attaining SAME distinct input: ordered rank-block
        // copies, low reachable sites in physical order then high sites.
        int l=bestlen;
        vector<int> source(n);
        iota(source.begin(),source.end(),0);
        if(l) for(int start=0;start+l<=n;start+=l) {
            int rank=start;
            for(int i=0;i<l;i++) if(reach[l-1-i]) source[start+i]=rank++;
            for(int i=0;i<l;i++) if(!reach[l-1-i]) source[start+i]=rank++;
            assert(rank==start+l);
        }
        for(int j=0;j<target;j++) {
            int g=gaps[j];
            for(int i=0;i+g<n;i++) assert(source[i]<source[i+g]);
        }
        ll actual=0;
        // Fixed q pairs cannot cross ordered blocks backwards. Independently
        // count each block by chain bit occupancy in physical order.
        if(l) for(int start=0;start+l<=n;start+=l) {
            vector<int> ones(q);
            for(int i=0;i<l;i++) {
                bool low=reach[l-1-i];
                if(low) actual+=ones[i%q];
                else ones[i%q]++;
            }
        }
        assert(actual==best);
        cout<<"{\"targetIndex\":"<<target<<",\"q\":"<<q
            <<",\"blockLength\":"<<bestlen<<",\"moves\":"<<best<<"}\n";
    }
}
