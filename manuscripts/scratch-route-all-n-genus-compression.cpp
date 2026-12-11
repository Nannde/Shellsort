#include <algorithm>
#include <cmath>
#include <iostream>
#include <vector>
int main(){for(int q:{32,64,128,192,256,384,512}){
 int cap=q*(q-1),c=cap,G=cap/2;std::vector<unsigned char>S(cap+1,0);S[0]=1;
 for(int x=1;x<=cap;x++)S[x]=(x>=q&&S[x-q])||(x>=q+1&&S[x-q-1]);
 int steps=0;double cost=0;std::vector<int>word,pack,delta;
 while(c>std::pow(double(q),1.35)&&steps<20000){
  int bestc=c,bestg=0,bestk=0,bestd=0,bestG=G;std::vector<unsigned char>best;
  for(int g=1;g<c;g++)if(!S[g]&&(2*g>=c||S[2*g])&&(3*g>=c||S[3*g])){
   int pk=2,pd=g;
   for(int d=1;d<q&&d<=g;d++){
    int k=1;while(k*d<=g&&S[g-k*d]&&(g+k*d>=c||S[g+k*d]))k++;
    if(k>pk){pk=k;pd=d;}
   }
   auto next=S;int nc=0,ng=G;
   for(int x=g;x<c;x++){next[x]|=next[x-g];if(next[x]&&!S[x])ng--;}
   for(int x=c-1;x>0;x--)if(!next[x]){nc=x+1;break;}
   long long gain=1LL*(G-ng)*pk,old=1LL*(G-bestG)*bestk;
   if(gain>old||(gain==old&&nc<bestc)){bestc=nc;bestg=g;bestk=pk;bestd=pd;bestG=ng;best.swap(next);}
  }
  if(!bestg)break;
  S.swap(best);word.push_back(bestg);pack.push_back(bestk);delta.push_back(bestd);c=bestc;G=bestG;steps++;cost+=1.0/bestk;
 }
 std::cout<<"q="<<q<<" c="<<c<<" steps="<<steps<<" fee="<<cost<<" fee/ln="<<cost/std::log(double(q))<<" fee/ln2="<<cost/std::log(double(q))/std::log(double(q))<<" word=";
 for(int i=0;i<std::min(20,int(word.size()));i++)std::cout<<word[i]<<":"<<pack[i]<<"@"<<delta[i]<<",";std::cout<<std::endl;
}}
