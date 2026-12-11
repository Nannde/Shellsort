// Independent ordinary insertion on q-major rank input, quotient-shifted gaps.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>
using U=uint64_t;

int main() {
    for(int p=1;p<=4;++p) {
        int R=1;for(int j=1;j<p;++j)R*=4;
        int K=p-1,q=(20*p+20)*R+1,t=(20*p+20)*K+10,n=t*q;
        std::vector<int>order(p);std::iota(order.begin(),order.end(),0);
        U words=0,movesSum=0,eventsSum=0,maxerror=0;
        U error=U(p)*(2*p+1)*(U(K)*q+U(R)*t);
        U descending=0,ascending=0;
        do {
            std::vector<int>x(2*n);
            for(int i=0;i<2*n;++i)x[i]=2*t*(q-1-i%q)+i/q;
            U moves=0,records=0;int maximum=-1;
            for(int j:order) {
                if(j>maximum){maximum=j;++records;}
                int r=1;for(int k=0;k<j;++k)r*=4;
                int a=(p-1-j)*q+r,g=n+a;
                for(int i=g;i<2*n;++i) {
                    int key=x[i],k=i;
                    while(k>=g && x[k-g]>key){x[k]=x[k-g];k-=g;++moves;}
                    x[k]=key;
                }
                for(int i=0;i+q<2*n;++i)assert(x[i]<x[i+q]);
            }
            U target=U(n)*records,diff=moves>target?moves-target:target-moves;
            assert(diff<=error);maxerror=std::max(maxerror,diff);
            bool desc=true,asc=true;
            for(int j=0;j<p;++j){desc&=order[j]==j;asc&=order[j]==p-1-j;}
            if(desc)descending=moves;if(asc)ascending=moves;
            ++words;movesSum+=moves;eventsSum+=records;
        } while(std::next_permutation(order.begin(),order.end()));
        std::cout<<"{\"p\":"<<p<<",\"q\":"<<q<<",\"t\":"<<t<<",\"n\":"<<n
                 <<",\"completeWords\":"<<words<<",\"movesSum\":"<<movesSum
                 <<",\"residueRecordsSum\":"<<eventsSum<<",\"maxActualCoreError\":"<<maxerror
                 <<",\"provedWordwiseError\":"<<error<<",\"numericDescendingMoves\":"<<descending
                 <<",\"numericAscendingMoves\":"<<ascending<<"}\n";
    }
}
