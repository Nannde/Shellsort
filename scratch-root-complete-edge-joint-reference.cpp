// Independent numeric full-edge-word enumeration, without marginal recurrences.
#include <algorithm>
#include <iostream>
#include <numeric>
#include <utility>
#include <vector>

int main() {
    for(int P=1;P<=3;++P) for(int Q=1;Q<=3;++Q) {
        int N=P+Q;
        std::vector<int> side(N);
        std::fill(side.begin()+P,side.end(),1);
        do {
            std::vector<int> x;
            for(int t=0;t<2;++t) for(int a=0;a<N;++a) if(side[a]==t) x.push_back(a);
            // Change physical order too, rather than assuming sorted sides.
            if(x[0]%2) std::reverse(x.begin(),x.begin()+P);
            if(x.back()%2) std::reverse(x.begin()+P,x.end());
            std::vector<std::pair<int,int>> edges;
            for(int i=0;i<P;++i) for(int j=0;j<Q;++j) edges.emplace_back(i,P+j);
            std::vector<int> word(edges.size());
            std::iota(word.begin(),word.end(),0);
            unsigned long long words=0,total=0;
            do {
                auto a=x;
                for(int k:word) {
                    auto [i,j]=edges[k];
                    if(a[i]>a[j]) {std::swap(a[i],a[j]);++total;}
                }
                ++words;
            } while(std::next_permutation(word.begin(),word.end()));
            std::cout<<"{\"P\":"<<P<<",\"Q\":"<<Q<<",\"input\":[";
            for(int i=0;i<N;++i) std::cout<<(i?",":"")<<x[i];
            std::cout<<"],\"words\":"<<words<<",\"movesSum\":"<<total<<"}\n";
        } while(std::next_permutation(side.begin(),side.end()));
    }
}
