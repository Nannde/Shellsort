#include <algorithm>
#include <cstdint>
#include <iostream>
#include <map>
#include <numeric>
#include <stdexcept>
#include <vector>
using namespace std;using ll=long long;

static ll mergeinv(vector<ll>& a,vector<ll>& tmp,int lo,int hi){
    if(hi-lo<=1)return 0;int mid=(lo+hi)/2;
    ll w=mergeinv(a,tmp,lo,mid)+mergeinv(a,tmp,mid,hi);
    int i=lo,j=mid,t=lo;
    while(i<mid && j<hi){if(a[i]<a[j])tmp[t++]=a[i++];else{tmp[t++]=a[j++];w+=mid-i;}}
    while(i<mid)tmp[t++]=a[i++];while(j<hi)tmp[t++]=a[j++];
    copy(tmp.begin()+lo,tmp.begin()+hi,a.begin()+lo);return w;
}
template<class T>static void jsonarray(const vector<T>& a){
    cout<<"[";for(size_t i=0;i<a.size();i++){if(i)cout<<",";cout<<a[i];}cout<<"]";
}
int main(){
    int n,p;if(!(cin>>n>>p))return 1;vector<int> gaps(p);for(int& q:gaps)cin>>q;
    int H=0;while((1LL<<H)<n)H++;int K=0;while((1<<K)<H+2)K++;
    if(K<3)throw runtime_error("smallK");int d=1<<(K-3),J=H/(2*K);
    vector<int> selected;map<int,ll> slopes;ll current=0;
    for(int t=1;t<=J;t++)selected.push_back((1<<(H-t*K))-1);
    for(auto it=selected.rbegin();it!=selected.rend();it++){current=2LL*(*it)-current;slopes[*it]=current;}
    ll initial=current,Vbar=1LL<<(H-3);vector<ll> a(n),chain,tmp;
    for(int i=0;i<n;i++)a[i]=i+initial*(2LL*(i%d)-(d-1))/2;
    vector<int> positions(n+2*Vbar,-1);
    vector<ll> fees,comparisons,protectedFees;ll coreCoords=0,pairChecks=0,W=0,C=0;
    auto fill_positions=[&](){
        fill(positions.begin(),positions.end(),-1);
        for(int i=0;i<n;i++){ll index=a[i]+Vbar;if(index<0 || index>=(ll)positions.size())throw runtime_error("keybox");positions[index]=i;}
    };
    auto core_check=[&](ll A){
        vector<ll> u(d);vector<bool> used(d,false);
        for(int r=0;r<d;r++){
            ll v=A*(2LL*r-(d-1))/2;
            int keyres=((r+v)%d+d)%d;
            if(used[keyres])throw runtime_error("notbijection");used[keyres]=true;u[keyres]=-v;
        }
        for(ll key=Vbar;key<n-Vbar;key++){
            if(positions[key+Vbar]!=key+u[key%d])throw runtime_error("coreposition");coreCoords++;
        }
    };
    fill_positions();core_check(current);
    for(int q:gaps){
        ll protectedCount=0;
        bool chosen=slopes.count(q);
        if(chosen){
            if(slopes[q]!=current)throw runtime_error("slopehistory");
            vector<int> physical(d);
            for(int r=0;r<d;r++){
                ll v=current*(2LL*r-(d-1))/2;
                physical[((r+v)%d+d)%d]=r;
            }
            for(ll key=2*Vbar;key<n-Vbar;key++){
                int r=physical[key%d];int i=positions[key+Vbar];
                for(int lag=1;lag<=r;lag++){
                    ll other=key-lag*(current-q);
                    if(other<Vbar || other>=n-Vbar)throw runtime_error("unprotectedpair");
                    if(positions[other+Vbar]!=i+lag*q)throw runtime_error("pairposition");
                    if(key<=other)throw runtime_error("notinverted");protectedCount++;pairChecks++;
                }
            }
        }else{
            for(int r=0;r<d;r++){
                int next=(r+q)%d;
                if(q+current*(next-r)<=0)throw runtime_error("nonselectedperiodactive");
            }
        }
        ll w=0,records=0;
        for(int r=0;r<q;r++){
            chain.clear();ll minimum=INT64_MAX;
            for(int i=r;i<n;i+=q){if(i!=r && a[i]<minimum)records++;minimum=min(minimum,a[i]);chain.push_back(a[i]);}
            tmp.resize(chain.size());w+=mergeinv(chain,tmp,0,chain.size());
            int j=0;for(int i=r;i<n;i+=q)a[i]=chain[j++];
        }
        ll c=w+n-q-records;
        if(w<protectedCount || c<w)throw runtime_error("paidlower");
        if(chosen)current=2LL*q-current;
        fill_positions();core_check(current);
        fees.push_back(w);comparisons.push_back(c);protectedFees.push_back(protectedCount);W+=w;C+=c;
    }
    if(!is_sorted(a.begin(),a.end()) || current!=0)throw runtime_error("notcompleted");
    cout<<"{\"n\":"<<n<<",\"H\":"<<H<<",\"K\":"<<K<<",\"d\":"<<d<<",\"selectedCount\":"<<J
        <<",\"initialSlope\":"<<initial<<",\"Vbar\":"<<Vbar<<",\"moves\":"<<W<<",\"comparisons\":"<<C
        <<",\"coreOriginalKeyCoordinates\":"<<coreCoords<<",\"protectedActualPairChecks\":"<<pairChecks
        <<",\"passMoves\":";jsonarray(fees);cout<<",\"passComparisons\":";jsonarray(comparisons);
    cout<<",\"protectedPassMoves\":";jsonarray(protectedFees);cout<<"}"<<endl;
}
