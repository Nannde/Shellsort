#include <algorithm>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <random>
#include <vector>

using namespace std;
using i64=long long;

struct Fee {i64 w=0,c=0; vector<i64> stages,comparisons,records;};

static i64 merges(vector<int>& a,vector<int>& tmp,int lo,int hi){
    if(hi-lo<=1)return 0;
    int mid=(lo+hi)/2;
    i64 W=merges(a,tmp,lo,mid)+merges(a,tmp,mid,hi);
    int i=lo,j=mid,t=lo;
    while(i<mid && j<hi){
        if(a[i]<a[j])tmp[t++]=a[i++];
        else {tmp[t++]=a[j++];W+=mid-i;}
    }
    while(i<mid)tmp[t++]=a[i++];
    while(j<hi)tmp[t++]=a[j++];
    copy(tmp.begin()+lo,tmp.begin()+hi,a.begin()+lo);
    return W;
}

static Fee cost(const vector<int>& input,const vector<int>& gaps,bool save=false){
    vector<int> a=input,chain,tmp;
    const int n=a.size();
    Fee f;
    for(int q:gaps){
        i64 w=0,nonroot=0;
        for(int r=0;r<q && r<n;r++){
            chain.clear();
            int minimum=n+1;
            bool first=true;
            for(int i=r;i<n;i+=q){
                if(a[i]<minimum){if(!first)nonroot++;minimum=a[i];}
                first=false;
                chain.push_back(a[i]);
            }
            tmp.resize(chain.size());
            w+=merges(chain,tmp,0,chain.size());
            int j=0;
            for(int i=r;i<n;i+=q)a[i]=chain[j++];
        }
        i64 c=w+n-q-nonroot;
        f.w+=w;f.c+=c;
        if(save){f.stages.push_back(w);f.comparisons.push_back(c);f.records.push_back(nonroot);}
    }
    if(!is_sorted(a.begin(),a.end()))throw runtime_error("incomplete word");
    return f;
}

template<class T> static void array_json(const vector<T>& a){
    cout<<"[";
    for(size_t j=0;j<a.size();j++){if(j)cout<<",";cout<<a[j];}
    cout<<"]";
}

int main(){
    int n,p,iterations;uint64_t seed;
    if(!(cin>>n>>p>>iterations>>seed))return 1;
    vector<int> gaps(p);for(int& q:gaps)cin>>q;
    mt19937_64 rng(seed);
    vector<int> current(n),best;
    iota(current.begin(),current.end(),0);
    i64 bestW=-1;int accepted=0;
    // The existing lexicographic residue source is only a starting point;
    // all subsequent states are unrestricted genuine permutations.
    vector<vector<int>> seeds;
    vector<int> reverse=current;std::reverse(reverse.begin(),reverse.end());seeds.push_back(reverse);
    for(int d:{4,8,16,32,64,128}){
        if(d>=n)continue;
        auto x=current;
        sort(x.begin(),x.end(),[&](int a,int b){return pair<int,int>(a%d,a)<pair<int,int>(b%d,b);});
        vector<int> ranks(n);for(int j=0;j<n;j++)ranks[x[j]]=j;
        seeds.push_back(ranks);
    }
    shuffle(current.begin(),current.end(),rng);seeds.push_back(current);
    for(auto& x:seeds){auto f=cost(x,gaps);if(f.w>bestW){bestW=f.w;best=x;}}
    current=best;i64 value=bestW;
    for(int t=0;t<iterations;t++){
        if(t>0 && t%1000==0){current=best;value=bestW;}
        auto proposed=current;
        int a=rng()%n,b=rng()%n;if(a>b)swap(a,b);
        switch(rng()%5){
            case 0:swap(proposed[a],proposed[b]);break;
            case 1:{int length=min(n-a,1+(int)(rng()%64));std::reverse(proposed.begin()+a,proposed.begin()+a+length);break;}
            case 2:{int length=min(n-a,1+(int)(rng()%32));shuffle(proposed.begin()+a,proposed.begin()+a+length,rng);break;}
            case 3:{int length=min({n-a,n-b,1+(int)(rng()%32)});for(int j=0;j<length;j++)swap(proposed[a+j],proposed[b+j]);break;}
            default:{int stride=1<<(rng()%8);int k=1+rng()%8;for(int j=0;j<k;j++){int i=(a+j*stride)%n,l=(b+j*stride)%n;swap(proposed[i],proposed[l]);}break;}
        }
        i64 next=cost(proposed,gaps).w;
        double temperature=max(1.0,0.03*n*(1.0-(t%1000)/1000.0));
        if(next>=value || uniform_real_distribution<double>(0,1)(rng)<exp((next-value)/temperature)){
            current.swap(proposed);value=next;accepted++;
        }
        if(value>bestW){bestW=value;best=current;}
    }
    auto f=cost(best,gaps,true);
    cout<<"{\"n\":"<<n<<",\"seed\":"<<seed<<",\"iterations\":"<<iterations
        <<",\"accepted\":"<<accepted<<",\"moves\":"<<f.w<<",\"comparisons\":"<<f.c
        <<",\"input\":";array_json(best);
    cout<<",\"passMoves\":";array_json(f.stages);
    cout<<",\"passComparisons\":";array_json(f.comparisons);
    cout<<",\"passNonrootRecords\":";array_json(f.records);
    cout<<"}"<<endl;
}
