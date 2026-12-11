// Independent literal selected-word q-sorted input and same-row E_q histories.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>
using U=uint64_t;

int main() {
    for(int p=1;p<=3;++p) {
        int q=1;for(int j=0;j<p;++j)q*=16;
        int t=2*p,n=t*q,N=2*n;std::vector<int>S;int a=1;
        for(int j=0;j<p;++j){S.push_back(a);a*=4;}
        for(int j=1;j<=p;++j)S.push_back(j*q);
        std::sort(S.begin(),S.end());
        U words=0,movesSum=0,comparisonsSum=0,gridChecks=0,rowSlots=0;
        do {
            std::vector<int>x(N),base(2*q);
            for(int i=0;i<N;++i)x[i]=2*t*(q-1-i%q)+i/q;
            for(int i=0;i<q;++i){base[i]=2*q-2-2*i;base[q+i]=2*q-1-2*i;}
            U moves=0,cmp=0;int threshold=0;
            for(int off:S) {
                U before=moves;int gap=n+off;
                for(int i=gap;i<N;++i) {
                    int key=x[i],j=i;
                    while(j>=gap) {
                        ++cmp;if(x[j-gap]<key)break;
                        x[j]=x[j-gap];j-=gap;++moves;
                    }
                    x[j]=key;
                }
                if(off>=q) {assert(moves==before);++gridChecks;}
                else {
                    U expected=0;
                    if(off>threshold){expected=U(t)*(q-off);threshold=2*off-threshold-1;}
                    assert(moves-before==expected);
                    for(int i=0;i<q-off;++i)if(base[i]>base[q+i+off])std::swap(base[i],base[q+i+off]);
                }
                for(int i=0;i+q<N;++i)assert(x[i]<x[i+q]);
                for(int k=0;k<t;++k)for(int r=0;r<q;++r) {
                    assert(x[k*q+r]==t*base[r]+k);
                    assert(x[n+k*q+r]==t*base[q+r]+k);rowSlots+=2;
                }
            }
            U comparisonExpected=U(2*p)*n-U(q)*p*(p+1)/2;
            int sum=0,a=1;for(int j=0;j<p;++j){sum+=a;a*=4;}
            comparisonExpected-=sum;assert(cmp==comparisonExpected);
            ++words;movesSum+=moves;comparisonsSum+=cmp;
        } while(std::next_permutation(S.begin(),S.end()));
        std::cout<<"{\"p\":"<<p<<",\"q\":"<<q<<",\"t\":"<<t<<",\"N\":"<<N
                 <<",\"completeWords\":"<<words<<",\"movesSum\":"<<movesSum
                 <<",\"comparisonSum\":"<<comparisonsSum<<",\"inertGridPassChecks\":"<<gridChecks
                 <<",\"sameRowNumericSlotChecks\":"<<rowSlots<<"}\n";
    }
}
