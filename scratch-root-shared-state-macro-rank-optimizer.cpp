// UNREGISTERED bounded exact max_INPUT E_WORD, sharing all392 current states.
// H! scales each exact marginal; no color-word enumeration or per-rank maxima.
#include <algorithm>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <limits>
#include <numeric>
#include <stdexcept>
#include <vector>

using U=uint32_t;
using U64=uint64_t;
struct Limit {};

struct Solver {
    int H,N;
    U masks,leftMask;
    U64 factorial=1,states=0,transitions=0;
    double timeout;
    std::chrono::steady_clock::time_point start;
    std::vector<U> memo;
    static constexpr U missing=std::numeric_limits<U>::max();
    Solver(int h,double seconds):H(h),N(2*h),masks(U(1)<<(2*h)),
        leftMask((U(1)<<h)-1),timeout(seconds),start(std::chrono::steady_clock::now()) {
        for(int k=1;k<=H;++k)factorial*=k;
        if(U64(H)*factorial>=missing)throw std::runtime_error("scale exceeds32-bit cell capacity");
        memo.assign(size_t(N)*masks,missing);
    }
    void check_limit() {
        if(std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count()>timeout)throw Limit{};
    }
    U fee(U low,int pos) {
        auto idx=size_t(pos)*masks+low;
        U cached=memo[idx];
        if(cached!=missing)return cached;
        ++states;
        if((states&8191)==0)check_limit();
        U upper=low|(U(1)<<pos),L=low&leftMask,R=low>>H;
        U UL=upper&leftMask,UR=upper>>H;
        U64 total=0;unsigned active=0;
        for(int d=0;d<H;++d) {
            U mask=(U(1)<<(H-d))-1;
            U swap=(~L)&(R>>d)&mask;
            U uswap=(~UL)&(UR>>d)&mask;
            if(!(swap|uswap))continue;
            U next=low^swap^(swap<<(H+d));
            U unext=upper^uswap^(uswap<<(H+d));
            U mark=next^unext;
            assert(mark && !(mark&(mark-1)));
            assert((next&~unext)==0);
            U64 credit=__builtin_popcount(swap&~uswap);
            assert(credit<=1);
            total+=credit*factorial+fee(next,__builtin_ctz(mark));
            ++active;++transitions;
        }
        assert(!active || total%active==0);
        U64 value=active?total/active:0;
        assert(value<missing);
        memo[idx]=U(value);
        return U(value);
    }
    void run() {
        std::vector<U64> joint(masks);
        std::vector<int8_t> choice(masks,-1);
        for(int64_t low=int64_t(masks)-2;low>=0;--low) {
            if((low&8191)==0)check_limit();
            U64 best=0;int arg=-1;
            U available=(masks-1)^U(low);
            while(available) {
                int pos=__builtin_ctz(available);available&=available-1;
                U64 val=fee(U(low),pos)+joint[U(low)|(U(1)<<pos)];
                if(arg<0 || val>best) {best=val;arg=pos;}
            }
            joint[low]=best;choice[low]=int8_t(arg);
        }
        U low=0;std::vector<int> input(N),path;
        for(int rank=0;rank<N;++rank) {
            int pos=choice[low];input[pos]=rank;path.push_back(pos);low|=U(1)<<pos;
        }
        U64 g=std::gcd(joint[0],factorial);
        std::cout<<"{\"status\":\"exact\",\"H\":"<<H<<",\"factorialScale\":"<<factorial
            <<",\"scaledJointMaximum\":"<<joint[0]<<",\"meanNumerator\":"<<joint[0]/g
            <<",\"meanDenominator\":"<<factorial/g<<",\"sharedMarginalStates\":"<<states
            <<",\"activeColorTransitions\":"<<transitions<<",\"worstExpectedInput\":[";
        for(int i=0;i<N;++i)std::cout<<(i?",":"")<<input[i];
        std::cout<<"],\"rankPath\":[";
        for(int i=0;i<N;++i)std::cout<<(i?",":"")<<path[i];
        std::cout<<"],\"scope\":\"Finite max_INPUT E_WORD along ONE common rank path; no all-H upper\"}\n";
    }
};

int main(int argc,char**argv) {
    if(argc!=2 && argc!=3 && argc!=5)return 2;
    int H=std::stoi(argv[1]);double seconds=argc==3?std::stod(argv[2]):40;
    if(H<1 || H>10 || seconds<=0)return 3;
    try {
        Solver solver(H,seconds);
        if(argc==5) {
            if(std::string(argv[2])!="--fee")return 4;
            U low=U(std::stoul(argv[3]));int pos=std::stoi(argv[4]);
            if(low>=solver.masks || pos<0 || pos>=2*H || (low>>pos&1))return 5;
            U value=solver.fee(low,pos);
            std::cout<<"{\"status\":\"exact\",\"H\":"<<H<<",\"lowMask\":"<<low
                     <<",\"marker\":"<<pos<<",\"scaledFee\":"<<value
                     <<",\"factorialScale\":"<<solver.factorial<<"}\n";
        } else solver.run();
    }
    catch(Limit&) {std::cout<<"{\"status\":\"unknown\",\"H\":"<<H<<",\"reason\":\"explicit wall limit; no objective value\"}\n";}
}
