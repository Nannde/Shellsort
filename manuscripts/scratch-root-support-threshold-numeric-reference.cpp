// Independent literal standard insertion, exact arbitrary support finite law.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>
using U=uint64_t;

struct Report {U words=0,total=0,passes=0;};
Report check(int n,std::vector<int>S) {
    std::sort(S.begin(),S.end());assert(n>=2*S.back());Report r;
    do {
        std::vector<int>x(2*n);
        for(int i=0;i<n;++i){x[i]=2*n-2-2*i;x[n+i]=2*n-1-2*i;}
        int threshold=0;U total=0,successes=0;
        for(int a:S) {
            U before=total;int gap=n+a;
            for(int i=gap;i<2*n;++i) {
                int key=x[i],j=i;
                while(j>=gap && x[j-gap]>key){x[j]=x[j-gap];j-=gap;++total;}
                x[j]=key;
            }
            U expected=0;
            if(a>threshold){expected=n-a;threshold=2*a-threshold-1;++successes;}
            assert(total-before==expected);
        }
        ++r.words;r.total+=total;r.passes+=successes;
    } while(std::next_permutation(S.begin(),S.end()));
    return r;
}
int main() {
    U words=0;int supports=0;
    for(int mask=1;mask<(1<<8);++mask) {
        std::vector<int>S;for(int a=1;a<=8;++a)if(mask>>(a-1)&1)S.push_back(a);
        auto r=check(16,S);words+=r.words;++supports;
    }
    std::cout<<"{\"allSmallSupports\":"<<supports<<",\"completeSupportWordHistories\":"<<words<<"}\n";
    for(int p=1;p<=5;++p) {
        int A=1;for(int j=1;j<p;++j)A*=4;
        std::vector<int>S;for(int a=1;a<=A;a*=4)S.push_back(a);
        for(int k=1;k<=p;++k)S.push_back((k*A+p-1)/p);
        std::sort(S.begin(),S.end());S.erase(std::unique(S.begin(),S.end()),S.end());
        auto r=check(2*A,S);
        std::cout<<"{\"p\":"<<p<<",\"n\":"<<2*A<<",\"supportSize\":"<<S.size()
                 <<",\"words\":"<<r.words<<",\"movesSum\":"<<r.total<<",\"effectivePassSum\":"<<r.passes<<"}\n";
    }
}
