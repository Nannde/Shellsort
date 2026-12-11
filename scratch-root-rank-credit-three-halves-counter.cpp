// Independent ALL-word ordinary insertion Shellsort replay. No DP import.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <numeric>
#include <string>
#include <vector>

void check(const std::string& left,const std::string& right) {
    const int H=left.size(), N=2*H;
    const std::string code=left+right;
    const int rank=std::count(code.begin(),code.end(),'0');
    int lower=0,upper=rank+1;
    std::vector<int> input(N),word(H),a(N);
    for(int i=0;i<N;i++) input[i]=code[i]=='0'?lower++:code[i]=='1'?rank:upper++;
    std::iota(word.begin(),word.end(),0);
    unsigned long long words=0,sum=0,beta_sum=0,moves=0;
    std::vector<unsigned long long> histogram(H+1);
    do {
        a=input;
        int alpha=0,beta=0;
        for(int d:word) {
            const int h=H+d;
            for(int i=h;i<N;i++) {
                const int key=a[i];
                int j=i;
                while(j>=h && a[j-h]>key) {
                    alpha+=a[j-h]==rank;
                    beta+=key==rank;
                    a[j]=a[j-h];j-=h;++moves;
                }
                a[j]=key;
            }
        }
        ++words;sum+=alpha;beta_sum+=beta;++histogram[alpha];
        const int end=std::find(a.begin(),a.end(),rank)-a.begin();
        assert(alpha-beta==int(code.find('1')<H)-int(end<H));
    } while(std::next_permutation(word.begin(),word.end()));
    std::cout<<"{\"H\":"<<H<<",\"rank\":"<<rank<<",\"input\":[";
    for(int i=0;i<N;i++) std::cout<<(i?",":"")<<input[i];
    std::cout<<"],\"words\":"<<words<<",\"alphaSum\":"<<sum
             <<",\"betaSum\":"<<beta_sum<<",\"wholeMovesSum\":"<<moves
             <<",\"alphaHistogram\":[";
    for(int i=0;i<=H;i++) std::cout<<(i?",":"")<<histogram[i];
    std::cout<<"]}"<<std::endl;
}

int main() {
    check("22012000","22220000");
    check("1202220000","2222200000");
}
