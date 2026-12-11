#include "guarded_shellsort.hpp"
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <tuple>

struct Item {
  int key,tag;bool valid=true;
  static inline std::uint64_t moves=0;
  Item(int k,int t):key(k),tag(t){}
  Item(const Item&)=default;Item&operator=(const Item&)=default;
  Item(Item&&other)noexcept:key(other.key),tag(other.tag){assert(other.valid);other.valid=false;++moves;}
  Item&operator=(Item&&other)noexcept {
    assert(this!=&other&&other.valid);key=other.key;tag=other.tag;valid=true;other.valid=false;++moves;return *this;
  }
};
using Event=std::tuple<int,int,int,int,bool>;
struct Less {
  std::vector<Event>*events;
  bool operator()(const Item&a,const Item&b)const {
    assert(a.valid&&b.valid);bool result=a.key<b.key;
    events->emplace_back(a.key,a.tag,b.key,b.tag,result);return result;
  }
};
int main(){
  std::uint64_t histories=0;
  for(int n=2;n<=8;++n){
    std::uint64_t codes=1;for(int i=0;i<n;++i)codes*=3;
    for(std::uint64_t code=0;code<codes;++code){
      std::vector<Item>original;auto x=code;
      for(int i=0;i<n;++i){original.emplace_back(x%3,i);x/=3;}
      std::vector<std::vector<std::size_t>>words={{1},{(std::size_t)n-1,1}};
      std::vector<std::size_t>all;for(int g=n-1;g>=1;--g)all.push_back(g);words.push_back(all);
      for(auto&word:words){
        auto a=original,b=original;std::vector<Event>left,right;
        Item::moves=0;dyadic_shellsort::standard(a,word,Less{&left});auto standard_moves=Item::moves;
        Item::moves=0;dyadic_shellsort::guarded(b,word,Less{&right});auto guarded_moves=Item::moves;
        assert(left==right&&standard_moves>=guarded_moves&&(standard_moves-guarded_moves)%2==0);
        for(int i=0;i<n;++i){assert(a[i].valid&&b[i].valid&&a[i].key==b[i].key&&a[i].tag==b[i].tag);if(i)assert(a[i-1].key<=a[i].key);}
        ++histories;
      }
    }
  }
  std::cout<<"PASS: "<<histories<<" duplicate-key tagged histories; value comparison traces and moves preserved\n";
}
