// Unregistered bounded actual-history laboratory. No asymptotic upper claim.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <random>
#include <set>
#include <string>
#include <vector>
using namespace std;
using i64 = long long;

struct Fee { i64 moves=0, comparisons=0; };
Fee pass(vector<int>& a,int g) {
    Fee f;
    for(int i=g;i<(int)a.size();++i) {
        int key=a[i],j=i;
        while(j>=g) {
            ++f.comparisons;
            if(a[j-g]<key) break;
            a[j]=a[j-g];j-=g;++f.moves;
        }
        a[j]=key;
    }
    return f;
}

vector<int> word(int R,int J,int variant) {
    set<int,greater<int>> gaps{1};
    mt19937_64 rng(375061ULL+R*100003ULL+J*1000003ULL+variant*10000019ULL);
    i64 h=1;
    for(int k=1;k<=J-2;++k) {
        h*=R;
        int count=min<i64>(2*k,h);
        for(int r=0;r<count;++r) {
            i64 lo=h+r*h/count, hi=h+(r+1)*h/count;
            int g=variant==0 ? h+r+1 :
                  variant==1 ? (lo+hi-1)/2 :
                  uniform_int_distribution<i64>(lo,hi-1)(rng);
            gaps.insert(g);
        }
    }
    return vector<int>(gaps.begin(),gaps.end());
}

vector<int> source(int n,int R,int J,int type) {
    vector<int>a(n);iota(a.begin(),a.end(),0);
    if(type==0) return a;
    if(type==1) { reverse(a.begin(),a.end());return a; }
    if(type==2) { rotate(a.begin(),a.begin()+n/2,a.end());return a; }
    if(type==3) {
        int h=n/2;
        for(int i=0;i<h;++i) {a[i]=2*i+1;a[h+i]=2*i;}
        return a;
    }
    if(type==4) {
        mt19937_64 rng(375611ULL+n*100003ULL);
        shuffle(a.begin(),a.end(),rng);return a;
    }
    int j=J/2,d=1;
    for(int k=0;k<j;++k)d*=R;
    int T=d/(2*j);
    vector<i64>F(d),raw(n);
    for(int r=0;r<d;++r)F[r]=i64(T)*min(r,d-r)/d;
    i64 sum=accumulate(F.begin(),F.end(),0LL);
    vector<int>indices(n);iota(indices.begin(),indices.end(),0);
    for(int i=0;i<n;++i)raw[i]=i+i64(d)*F[i%d]-sum;
    sort(indices.begin(),indices.end(),[&](int i,int k){return raw[i]<raw[k];});
    for(int rank=0;rank<n;++rank)a[indices[rank]]=rank;
    return a;
}

int main(int argc,char**argv) {
    if(argc!=4)return 2;
    int R=stoi(argv[1]),J=stoi(argv[2]),variant=stoi(argv[3]);
    i64 nn=1;for(int k=0;k<J;++k){nn*=R;if(nn>1048576)return 3;}
    int n=nn;
    auto gaps=word(R,J,variant);
    i64 baseline=0;for(int g:gaps)baseline+=n-g;
    cout<<"{\"R\":"<<R<<",\"J\":"<<J<<",\"N\":"<<n
        <<",\"variant\":"<<variant<<",\"scanBaseline\":"<<baseline<<",\"word\":[";
    for(size_t i=0;i<gaps.size();++i){if(i)cout<<',';cout<<gaps[i];}
    cout<<"],\"histories\":[";
    for(int type=0;type<6;++type) {
        if(type)cout<<',';
        auto a=source(n,R,J,type);i64 W=0,C=0;
        vector<Fee>fees;
        for(int g:gaps){auto f=pass(a,g);W+=f.moves;C+=f.comparisons;fees.push_back(f);}
        if(!is_sorted(a.begin(),a.end()))return 4;
        if(C<baseline || C<W)return 5;
        cout<<"{\"inputType\":"<<type<<",\"moves\":"<<W<<",\"comparisons\":"<<C
            <<",\"passFees\":[";
        for(size_t i=0;i<fees.size();++i){if(i)cout<<',';cout<<'['<<fees[i].moves<<','<<fees[i].comparisons<<']';}
        cout<<"]}";
    }
    cout<<"]}\n";
}
