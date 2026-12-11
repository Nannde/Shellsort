#include <algorithm>
#include <cmath>
#include <iostream>
#include <vector>
// Forward constructive search only. Every added gap has 2g,3g already held.
// The finite table is numerical-semigroup membership, never sampled arrays.
int main(){
 for(int q: {192,256,384,512}){
  int cap=q*(q-1);std::vector<unsigned char>S(cap+1,0);S[0]=1;
  for(int x=1;x<=cap;x++)S[x]=(x>=q&&S[x-q])||(x>=q+1&&S[x-q-1]);
  int c=cap,steps=0;std::vector<int>word;
  while(c>std::pow(double(q),1.35)&&steps<1000){
   int bestc=c,bestg=0;std::vector<unsigned char>best;
   for(int g=1;g<c;g++)if(!S[g]&&(2*g>=c||S[2*g])&&(3*g>=c||S[3*g])){
    auto next=S;int nc=0;
    for(int x=g;x<c;x++)next[x]|=next[x-g];
    for(int x=c-1;x>0;x--)if(!next[x]){nc=x+1;break;}
    if(nc<bestc||(nc==bestc&&g>bestg)){bestc=nc;bestg=g;best.swap(next);}
   }
   if(!bestg)break;
   S.swap(best);word.push_back(bestg);c=bestc;steps++;
  }
  std::cout<<"q="<<q<<" c="<<c<<" steps="<<steps<<" /lnq="<<steps/std::log(double(q))<<" word=";
  for(int g:word)std::cout<<g<<",";std::cout<<std::endl;
 }
}
