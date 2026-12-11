// UNREGISTERED exact bounded history test. Not an asymptotic upper theorem.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
using i64=long long;
struct Fee{i64 W=0,C=0;};
Fee run(vector<int> a,const vector<int>&word){
    Fee f;int n=a.size();
    for(int g:word)for(int i=g;i<n;++i){
        int key=a[i],j=i;
        while(j>=g){++f.C;if(a[j-g]<key)break;a[j]=a[j-g];j-=g;++f.W;}
        a[j]=key;
    }
    if(!is_sorted(a.begin(),a.end()))throw 1;
    return f;
}
void orders(const vector<vector<int>>&bands,int depth,vector<int>&prefix,vector<vector<int>>&out){
    if(depth==(int)bands.size()){out.push_back(prefix);return;}
    auto b=bands[depth];sort(b.begin(),b.end());
    do{
        prefix.insert(prefix.end(),b.begin(),b.end());orders(bands,depth+1,prefix,out);
        prefix.resize(prefix.size()-b.size());
    }while(next_permutation(b.begin(),b.end()));
}
void emit(const vector<int>&v){cout<<'[';for(size_t i=0;i<v.size();++i){if(i)cout<<',';cout<<v[i];}cout<<']';}
int main(int argc,char**argv){
    if(argc!=2)return 2;int n=stoi(argv[1]);if(n<2||n>9)return 3;
    int top=1;while(2*top<n)top*=2;
    vector<vector<int>>bands;
    for(int lo=top;lo>=1;lo/=2){vector<int>b;for(int g=lo;g<min(2*lo,n);++g)b.push_back(g);bands.push_back(b);}
    vector<vector<int>>words;vector<int>prefix;orders(bands,0,prefix,words);
    cout<<"{\"N\":"<<n<<",\"scope\":\"ALL input permutations and ALL descending-dyadic-band full-support orders at this N only\",\"rows\":[";
    for(size_t r=0;r<words.size();++r){
        auto word=words[r];vector<int>x(n);iota(x.begin(),x.end(),0);
        i64 count=0,SW=0,SC=0,maxW=-1,maxC=-1;vector<int>witness;
        do{auto f=run(x,word);++count;SW+=f.W;SC+=f.C;if(f.W>maxW){maxW=f.W;witness=x;}maxC=max(maxC,f.C);}
        while(next_permutation(x.begin(),x.end()));
        if(r)cout<<',';cout<<"{\"word\":";emit(word);
        cout<<",\"inputPermutations\":"<<count<<",\"maxMoves\":"<<maxW<<",\"maxComparisons\":"<<maxC
            <<",\"sumMoves\":"<<SW<<",\"sumComparisons\":"<<SC<<",\"worstMoveInput\":";emit(witness);cout<<'}';
    }
    cout<<"]}\n";
}
