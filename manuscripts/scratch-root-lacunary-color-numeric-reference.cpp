// Independent literal insertion and wordwise lacunary record costs.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>

int main() {
    using U=uint64_t;
    for(int p=1;p<=4;++p) {
        int n=1;for(int j=0;j<p;++j)n*=16;
        std::vector<int> offsets;int a=1;
        for(int j=0;j<p;++j){offsets.push_back(a);a*=4;}
        int A=offsets.back();U error=U(p)*(2*p+1)*A;
        std::vector<int>x(2*n);
        for(int i=0;i<n;++i){x[i]=2*n-2-2*i;x[n+i]=2*n-1-2*i;}
        U words=0,movesSum=0,recordsSum=0,maxError=0,comparisonsSum=0;
        do {
            auto y=x;U moves=0,records=0,comparisons=0,weightedRecordCost=0;int maximum=0;
            for(int off:offsets) {
                bool record=off>maximum;U before=moves;
                if(record){maximum=off;++records;weightedRecordCost+=n-off;}
                int gap=n+off;
                for(int i=gap;i<2*n;++i) {
                    int key=y[i],j=i;
                    while(j>=gap) {
                        ++comparisons;
                        if(y[j-gap]<key)break;
                        y[j]=y[j-gap];j-=gap;++moves;
                    }
                    y[j]=key;
                }
                assert(moves-before==U(record?n-off:0));
            }
            assert(moves==weightedRecordCost);
            U ref=U(n)*records;
            U diff=moves>ref?moves-ref:ref-moves;
            assert(diff<=error);maxError=std::max(maxError,diff);
            U expected=U(p)*n;for(int off:offsets)expected-=off;
            assert(comparisons==expected);
            ++words;movesSum+=moves;recordsSum+=records;comparisonsSum+=comparisons;
        } while(std::next_permutation(offsets.begin(),offsets.end()));
        std::cout<<"{\"p\":"<<p<<",\"n\":"<<n<<",\"words\":"<<words
                 <<",\"movesSum\":"<<movesSum<<",\"recordsSum\":"<<recordsSum
                 <<",\"comparisonSum\":"<<comparisonsSum<<",\"maxRecordCostError\":"<<maxError
                 <<",\"provedWordwiseError\":"<<error<<"}\n";
    }
}
