// UNREGISTERED exact deterministic numeric rank-path max for a FIXED macro word.
#include <algorithm>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
int main(){for(int H=2;H<=10;H++){
 int M=1;while(M<H)M*=2;vector<int>word;
 for(int bit=M;bit>=1;bit/=2)for(int p=bit;p<=M;p+=2*bit)if(p<=H)word.push_back(p-1);
 int N=2*H,ALL=(1<<N)-1;vector<int>dp(ALL+1),choose(ALL+1,-1);
 for(int mask=ALL-1;mask>=0;mask--){
  for(int z=0;z<N;z++)if(!(mask>>z&1)){
   int low=mask,mark=z,fee=0;
   for(int d:word)for(int i=0;i<H-d;i++){
    int j=H+i+d,a=i==mark?1:(low>>i&1)?0:2,b=j==mark?1:(low>>j&1)?0:2;
    if(a>b){
     if(a==1){mark=j;fee++;}
     if(b==1)mark=i;
     if(b==0)low|=1<<i;else low&=~(1<<i);
     if(a==0)low|=1<<j;else low&=~(1<<j);
    }
   }
   int value=fee+dp[mask|(1<<z)];if(value>dp[mask]){dp[mask]=value;choose[mask]=z;}
  }
 }
 vector<int>x(N);int mask=0;for(int r=0;r<N;r++){int z=choose[mask];x[z]=r;mask|=1<<z;}
 vector<int>a=x;int W=0;for(int d:word)for(int i=0;i<H-d;i++){int j=H+i+d;if(a[i]>a[j]){swap(a[i],a[j]);W++;}}
 if(W!=dp[0])return 2;
 cout<<"H="<<H<<" maxW="<<dp[0]<<" ratio="<<(double)dp[0]/H<<" x=";for(auto v:x)cout<<v<<",";cout<<endl;
}}
