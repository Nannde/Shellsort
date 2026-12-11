#pragma once
#include <cstddef>
#include <functional>
#include <stdexcept>
#include <utility>
#include <vector>

namespace dyadic_shellsort {
// Completed-execution contract: value-preserving moves, value-based pure
// strict weak order, stable vector storage. Exception paths are not equal.
template<class T,class Compare=std::less<T>>
void standard(std::vector<T>&a,const std::vector<std::size_t>&gaps,Compare less={}) {
  for(auto g:gaps) {
    if(g==0||g>=a.size())throw std::invalid_argument("illegal gap");
    for(std::size_t i=g;i<a.size();++i) {
      T key=std::move(a[i]);auto j=i;
      while(j>=g&&less(key,a[j-g])) {a[j]=std::move(a[j-g]);j-=g;}
      a[j]=std::move(key);
    }
  }
}
template<class T,class Compare=std::less<T>>
void guarded(std::vector<T>&a,const std::vector<std::size_t>&gaps,Compare less={}) {
  for(auto g:gaps) {
    if(g==0||g>=a.size())throw std::invalid_argument("illegal gap");
    for(std::size_t i=g;i<a.size();++i) {
      if(!less(a[i],a[i-g]))continue;
      T key=std::move(a[i]);auto j=i;
      do {a[j]=std::move(a[j-g]);j-=g;} while(j>=g&&less(key,a[j-g]));
      a[j]=std::move(key);
    }
  }
}
}
