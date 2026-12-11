#include <algorithm>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <random>
#include <stdexcept>
#include <vector>
using namespace std;
using i64=long long;

static bool sorted_at(const vector<int>& a,int q){
    for(int i=0;i+q<(int)a.size();i++)if(a[i]>a[i+q])return false;
    return true;
}
static bool local_old_sorted(const vector<int>& a,int i,int j,const vector<int>& old){
    int n=a.size();
    for(int q:old){
        for(int r:{i,j}){
            if(r>=q && a[r-q]>a[r])return false;
            if(r+q<n && a[r]>a[r+q])return false;
        }
    }
    return true;
}
static i64 inversion_q(const vector<int>& a,int q){
    i64 w=0;int n=a.size();
    for(int i=0;i<n;i++)for(int j=i+q;j<n;j+=q)w+=a[i]>a[j];
    return w;
}
static vector<int> complete(vector<int> a,int q){
    vector<int> chain;
    for(int r=0;r<q && r<(int)a.size();r++){
        chain.clear();for(int i=r;i<(int)a.size();i+=q)chain.push_back(a[i]);
        sort(chain.begin(),chain.end());int j=0;
        for(int i=r;i<(int)a.size();i+=q)a[i]=chain[j++];
    }
    return a;
}
template<class T>static void json_array(const vector<T>& a){
    cout<<"[";for(size_t j=0;j<a.size();j++){if(j)cout<<",";cout<<a[j];}cout<<"]";
}

struct History {vector<int> a;vector<i64> fees;i64 total=0;};

static void beam_search(int n,const vector<int>& gaps,int iterations,int width,int branches,uint64_t seed){
    mt19937_64 rng(seed);
    const int p=gaps.size();
    History initial;initial.a.resize(n);iota(initial.a.begin(),initial.a.end(),0);initial.fees.resize(p);
    vector<History> beam{initial};
    vector<int> kept,generated;
    i64 proposals=0,legal=0;
    for(int k=p-1;k>=0;k--){
        const int q=gaps[k];vector<int> old(gaps.begin(),gaps.begin()+k);
        vector<History> children;
        for(const auto& parent:beam){
            if(!sorted_at(parent.a,q))throw runtime_error("invalid beam poststate");
            // Keep the genuine no-op inverse too: local high fee is not mandatory.
            children.push_back(parent);
            for(int trial=0;trial<branches;trial++){
                auto x=parent.a,best=x;i64 fee=0,bestFee=0;
                for(int t=0;t<iterations;t++){
                    int i=rng()%n;
                    int forward=(n-1-i)/q,backward=i/q;
                    int delta=(int)(rng()%(forward+backward+1))-backward;
                    if(!delta)continue;
                    if(t%2==0)delta=(rng()%2?1:-1)*(1+rng()%4);
                    int j=i+delta*q;if(j<0 || j>=n)continue;
                    if(i>j)swap(i,j);
                    int low=min(x[i],x[j]),high=max(x[i],x[j]);i64 change=1;
                    for(int h=i+q;h<j;h+=q)if(low<x[h] && x[h]<high)change+=2;
                    if(x[i]>x[j])change=-change;
                    swap(x[i],x[j]);proposals++;
                    if(!local_old_sorted(x,i,j,old)){swap(x[i],x[j]);continue;}
                    legal++;
                    double temperature=max(0.2,2.0*(1.0-t/(double)iterations));
                    if(change>=0 || uniform_real_distribution<double>(0,1)(rng)<exp(change/temperature)){
                        fee+=change;
                        if(fee>bestFee){bestFee=fee;best=x;}
                    }else swap(x[i],x[j]);
                }
                for(int h:old)if(!sorted_at(best,h))throw runtime_error("invalid beam old order");
                if(complete(best,q)!=parent.a || inversion_q(best,q)!=bestFee)
                    throw runtime_error("invalid beam inverse");
                auto child=parent;child.a=best;child.total+=bestFee;child.fees[k]=bestFee;
                children.push_back(move(child));
            }
        }
        generated.push_back(children.size());
        sort(children.begin(),children.end(),[](const History& a,const History& b){return a.total>b.total;});
        beam.clear();
        for(auto& child:children){
            bool duplicate=false;
            for(const auto& saved:beam){
                if(saved.a==child.a){
                    if(saved.total!=child.total)throw runtime_error("deterministic suffix cost mismatch");
                    duplicate=true;break;
                }
            }
            if(!duplicate)beam.push_back(move(child));
            if((int)beam.size()==width)break;
        }
        kept.push_back(beam.size());
    }
    const auto& winner=beam.front();auto a=winner.a;
    for(int k=0;k<p;k++){
        if(inversion_q(a,gaps[k])!=winner.fees[k])throw runtime_error("beam forward fee mismatch");
        a=complete(a,gaps[k]);
    }
    if(!is_sorted(a.begin(),a.end()))throw runtime_error("beam word incomplete");
    cout<<"{\"n\":"<<n<<",\"seed\":"<<seed<<",\"iterationsPerStage\":"<<iterations
        <<",\"beamWidth\":"<<width<<",\"branchesPerParent\":"<<branches
        <<",\"proposals\":"<<proposals<<",\"legalProposals\":"<<legal
        <<",\"moves\":"<<winner.total<<",\"input\":";
    json_array(winner.a);cout<<",\"passMoves\":";json_array(winner.fees);
    cout<<",\"layerKeptStates\":";json_array(kept);
    cout<<",\"layerGeneratedStates\":";json_array(generated);cout<<"}"<<endl;
}

int main(int argc,char** argv){
    int n,p,iterations,restarts;uint64_t seed;
    if(!(cin>>n>>p>>iterations>>restarts>>seed))return 1;
    int width=0,branches=0;
    if(argc>1)cin>>width>>branches;
    vector<int> gaps(p);for(int& q:gaps)cin>>q;
    if(argc>1){beam_search(n,gaps,iterations,width,branches,seed);return 0;}
    mt19937_64 rng(seed);
    vector<int> winner;vector<i64> winnerFees;i64 winnerCost=-1;
    i64 proposals=0,legal=0,accepted=0;
    for(int restart=0;restart<restarts;restart++){
        vector<int> y(n);iota(y.begin(),y.end(),0);
        vector<i64> fees(p);i64 whole=0;
        for(int k=p-1;k>=0;k--){
            const int q=gaps[k];vector<int> old(gaps.begin(),gaps.begin()+k);
            if(!sorted_at(y,q))throw runtime_error("poststate not q sorted");
            for(int h:old)if(!sorted_at(y,h))throw runtime_error("poststate not old sorted");
            auto x=y,best=y;i64 value=0,bestW=0;
            for(int t=0;t<iterations;t++){
                int i=rng()%n,chainLength=(n-1-i)/q;
                int backwards=i/q;
                int delta=(int)(rng()%(chainLength+backwards+1))-backwards;
                if(!delta)continue;
                // Shorter chain-index jumps expose feasible near-boundary swaps.
                if(t%2==0){delta=(rng()%2?1:-1)*(1+rng()%4);}
                int j=i+delta*q;if(j<0 || j>=n)continue;
                if(i>j)swap(i,j);
                int low=min(x[i],x[j]),high=max(x[i],x[j]);
                i64 change=1;
                for(int h=i+q;h<j;h+=q)if(low<x[h] && x[h]<high)change+=2;
                if(x[i]>x[j])change=-change;
                swap(x[i],x[j]);proposals++;
                if(!local_old_sorted(x,i,j,old)){swap(x[i],x[j]);continue;}
                legal++;
                double temperature=max(0.2,2.0*(1.0-t/(double)iterations));
                if(change>=0 || uniform_real_distribution<double>(0,1)(rng)<exp(change/temperature)){
                    value+=change;accepted++;
                    if(value>bestW){bestW=value;best=x;}
                }else swap(x[i],x[j]);
            }
            x=best;
            for(int h:old)if(!sorted_at(x,h))throw runtime_error("invalid prestate");
            if(complete(x,q)!=y)throw runtime_error("invalid fixed chain fiber");
            if(inversion_q(x,q)!=bestW)throw runtime_error("incorrect inversion delta");
            fees[k]=bestW;whole+=bestW;y.swap(x);
        }
        auto a=y;
        for(int k=0;k<p;k++){
            if(inversion_q(a,gaps[k])!=fees[k])throw runtime_error("history fee mismatch");
            a=complete(a,gaps[k]);
        }
        if(!is_sorted(a.begin(),a.end()))throw runtime_error("not sorted");
        if(whole>winnerCost){winnerCost=whole;winner=y;winnerFees=fees;}
    }
    cout<<"{\"n\":"<<n<<",\"seed\":"<<seed<<",\"iterationsPerStage\":"<<iterations
        <<",\"restarts\":"<<restarts<<",\"proposals\":"<<proposals<<",\"legalProposals\":"<<legal
        <<",\"accepted\":"<<accepted<<",\"moves\":"<<winnerCost<<",\"input\":";
    json_array(winner);cout<<",\"passMoves\":";json_array(winnerFees);cout<<"}"<<endl;
}
