// Independent literal standard insertion reference; no binary DP or memoization.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>
using U64=uint64_t;

U64 run_sum(const std::vector<int>& x,int H,U64& words) {
    std::vector<int> order(H);std::iota(order.begin(),order.end(),0);
    U64 sum=0;words=0;
    do {
        auto a=x;
        for(int d:order) {
            int gap=H+d;
            for(int i=gap;i<2*H;++i) {
                int key=a[i],j=i;
                while(j>=gap && a[j-gap]>key) {a[j]=a[j-gap];j-=gap;++sum;}
                a[j]=key;
            }
        }
        ++words;
    } while(std::next_permutation(order.begin(),order.end()));
    return sum;
}

int main(int argc,char**argv) {
    if(argc<2)return 2;
    int H=std::stoi(argv[1]);
    if(H<1 || H>10)return 3;
    if(argc==2) {
        if(H>4)return 4;
        std::vector<int>x(2*H),witness;std::iota(x.begin(),x.end(),0);
        U64 best=0,inputs=0,words=0;
        do {
            U64 sum=run_sum(x,H,words);
            if(sum>best) {best=sum;witness=x;}
            ++inputs;
        } while(std::next_permutation(x.begin(),x.end()));
        std::cout<<"{\"H\":"<<H<<",\"allInputCount\":"<<inputs
                 <<",\"wordsPerInput\":"<<words<<",\"maxSum\":"<<best<<"}\n";
    } else {
        if(argc!=2+2*H)return 5;
        std::vector<int>x;
        for(int i=0;i<2*H;++i)x.push_back(std::stoi(argv[i+2]));
        auto sorted=x;std::sort(sorted.begin(),sorted.end());
        for(int i=0;i<2*H;++i)if(sorted[i]!=i)return 6;
        U64 words=0,sum=run_sum(x,H,words);
        std::cout<<"{\"H\":"<<H<<",\"allWordCount\":"<<words<<",\"movesSum\":"<<sum<<"}\n";
    }
}
