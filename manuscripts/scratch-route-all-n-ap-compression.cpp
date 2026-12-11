#include <algorithm>
#include <cmath>
#include <iostream>
#include <vector>
int main(){for(int q:{32,64,128,192,256,384,512}){
 int cap=q*(q-1),c=cap;std::vector<unsigned char>S(cap+1,0);S[0]=1;
 for(int x=1;x<=cap;x++)S[x]=(x>=q&&S[x-q])||(x>=q+1&&S[x-q-1]);
 int steps=0;double cost=0;std::vector<int>word,pack,delta;
 while(c>std::pow(double(q),1.35)&&steps<20000){
  int bestc=c,bestg=0;std::vector<unsigned char>best;
  for(int g=1;g<c;g++)if(!S[g]&&(2*g>=c||S[2*g])&&(3*g>=c||S[3*g])){
   auto next=S;int nc=0;
   for(int x=g;x<c;x++)next[x]|=next[x-g];
   for(int x=c-1;x>0;x--)if(!next[x]){nc=x+1;break;}
   if(nc<bestc||(nc==bestc&&g>bestg)){bestc=nc;bestg=g;best.swap(next);}
  }
  if(!bestg)break;
  int bestk=2,bestd=bestg;
  for(int d=1;d<q&&d<=bestg;d++){
   int k=1;while(k*d<=bestg&&S[bestg-k*d]&&(bestg+k*d>=c||S[bestg+k*d]))k++;
   if(k>bestk){bestk=k;bestd=d;}
  }
  S.swap(best);word.push_back(bestg);pack.push_back(bestk);delta.push_back(bestd);c=bestc;steps++;cost+=1.0/bestk;
 }
 std::cout<<"q="<<q<<" c="<<c<<" steps="<<steps<<" fee="<<cost<<" fee/ln="<<cost/std::log(double(q))<<" fee/ln2="<<cost/std::log(double(q))/std::log(double(q))<<" word=";
 for(int i=0;i<std::min(20,int(word.size()));i++)std::cout<<word[i]<<":"<<pack[i]<<"@"<<delta[i]<<",";std::cout<<std::endl;
}}
