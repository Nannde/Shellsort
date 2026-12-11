#include <algorithm>
#include <cmath>
#include <iostream>
#include <vector>
int main(){for(int q:{16,32,64,128,256,512,1024,2048,4096}){
 int cap=q*(q-1),c=cap;std::vector<unsigned char>S(cap+1,0);S[0]=1;
 for(int x=1;x<=cap;x++)S[x]=(x>=q&&S[x-q])||(x>=q+1&&S[x-q-1]);
 int steps=0;std::vector<int>word;
 while(c>std::pow(double(q),1.35)&&steps<100000){
  int g=0;for(int x=1;x<c;x++)if(!S[x]&&(2*x>=c||S[2*x])&&(3*x>=c||S[3*x])){g=x;break;}
  if(!g)break;
  for(int x=g;x<c;x++)S[x]|=S[x-g];
  while(c>0&&S[c-1])c--;
  word.push_back(g);steps++;
 }
 std::cout<<"q="<<q<<" c="<<c<<" steps="<<steps<<" /ln2="<<steps/std::log(double(q))/std::log(double(q))<<" word=";
 for(int i=0;i<std::min(15,int(word.size()));i++)std::cout<<word[i]<<",";std::cout<<std::endl;
}}
