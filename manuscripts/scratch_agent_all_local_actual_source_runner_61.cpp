#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <string>
#include <vector>

static std::uint64_t root_inv(const std::vector<int>& x) {
    std::uint64_t ones=0, out=0;
    for (int a:x) if (a>=int(x.size()/2)) ++ones; else out+=ones;
    return out;
}

int main() {
    int n, m, cases;
    std::cin>>n>>m>>cases;
    std::vector<int> gaps(m);
    for (auto& g:gaps) std::cin>>g;
    for (int c=0;c<cases;++c) {
        std::string name; std::cin>>name;
        std::vector<int> x(n), sorted;
        for (auto& a:x) std::cin>>a;
        sorted=x; std::sort(sorted.begin(),sorted.end());
        for (int i=0;i<n;++i) assert(sorted[i]==i);
        std::uint64_t total=0, cross_total=0, previous=root_inv(x);
        std::vector<std::uint64_t> moves, crosses, reserves;
        for (int q:gaps) {
            std::uint64_t w=0, cross=0;
            for (int i=q;i<n;++i) {
                int p=i;
                while (p>=q && x[p-q]>x[p]) {
                    cross+=(x[p-q]>=n/2 && x[p]<n/2);
                    std::swap(x[p-q],x[p]); p-=q; ++w;
                }
            }
            auto now=root_inv(x);
            assert(previous-now==std::uint64_t(q)*cross);
            previous=now; total+=w; cross_total+=cross;
            moves.push_back(w); crosses.push_back(cross); reserves.push_back(now);
        }
        for (int i=0;i<n;++i) assert(x[i]==i);
        std::cout<<name<<' '<<total<<' '<<cross_total;
        for (auto v:moves) std::cout<<' '<<v;
        for (auto v:crosses) std::cout<<' '<<v;
        for (auto v:reserves) std::cout<<' '<<v;
        std::cout<<'\n';
    }
}
