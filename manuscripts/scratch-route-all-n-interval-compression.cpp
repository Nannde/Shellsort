#include <algorithm>
#include <cmath>
#include <iostream>
#include <vector>
int main(){for(int q:{32,64,128,192,256,384,512}){
 int cap=q*(q-1),c=cap,G=cap/2;std::vector<unsigned char>S(cap+1,0);S[0]=1;
 for(int x=1;x<=cap;x++)S[x]=(x>=q&&S[x-q])||(x>=q+1&&S[x-q-1]);
 int steps=0;double cost=0;std::vector<int>word,ca,cb;
 while(c>std::pow(double(q),1.35)&&steps<20000){
  int bc=c,bg=0,ba=1,bb=1,bG=G;std::vector<unsigned char>best;
  for(int g=1;g<c;g++)if(!S[g]&&(2*g>=c||S[2*g])&&(3*g>=c||S[3*g])){
   int pa=1,pb=1;
   for(int a=1;a<q&&a<=g;){
    if(!S[g-a]||(g+a<c&&!S[g+a])){a++;continue;}
    int b=a;while(b+1<q&&b+1<=g&&S[g-b-1]&&(g+b+1>=c||S[g+b+1]))b++;
    if(b>=2*a-1&&1LL*a*(pa+pb)<1LL*pa*(a+b)){pa=a;pb=b;}
    a=b+1;
   }
   auto next=S;int nc=0,ng=G;
   for(int x=g;x<c;x++){next[x]|=next[x-g];if(next[x]&&!S[x])ng--;}
   for(int x=c-1;x>0;x--)if(!next[x]){nc=x+1;break;}
   long long left=1LL*(G-ng)*(pa+pb)*ba,right=1LL*(G-bG)*(ba+bb)*pa;
   if(left>right||(left==right&&nc<bc)){bc=nc;bg=g;ba=pa;bb=pb;bG=ng;best.swap(next);}
  }
  if(!bg)break;
  S.swap(best);word.push_back(bg);ca.push_back(ba);cb.push_back(bb);c=bc;G=bG;steps++;cost+=double(ba)/(ba+bb);
 }
 std::cout<<"q="<<q<<" c="<<c<<" steps="<<steps<<" fee="<<cost<<" fee/ln="<<cost/std::log(double(q))<<" fee/ln2="<<cost/std::log(double(q))/std::log(double(q))<<" word=";
 for(int i=0;i<std::min(20,int(word.size()));i++)std::cout<<word[i]<<":"<<ca[i]<<"/"<<(ca[i]+cb[i])<<",";std::cout<<std::endl;
}}
