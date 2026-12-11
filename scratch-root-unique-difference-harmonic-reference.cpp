// Independent full active-word ORDINARY insertion reference for sparse macros.
#include <algorithm>
#include <cassert>
#include <iostream>
#include <numeric>
#include <vector>

int main() {
    for(int m=1;m<=3;m++) {
        const int H=m*m+1,N=2*H;
        std::vector<int> x(N,-1),word(m*m),a(N);
        for(int i=0;i<m;i++) {
            x[i]=H+i;
            x[H+m*(i+1)]=H-m+i;
        }
        int lo=0,hi=H+m;
        for(int i=0;i<H;i++) if(x[i]<0) x[i]=lo++;
        for(int i=H;i<N;i++) if(x[i]<0) x[i]=hi++;
        std::iota(word.begin(),word.end(),1);
        std::vector<unsigned long long> credits(N);
        unsigned long long words=0,moves=0;
        do {
            a=x;
            // Color0 is permanently inert and fixed first; uniform restriction
            // of all H colors is exactly the permutation below.
            for(int d:word) {
                const int h=H+d;
                for(int i=h;i<N;i++) {
                    int key=a[i],j=i;
                    while(j>=h && a[j-h]>key) {
                        ++credits[a[j-h]];
                        ++moves;
                        a[j]=a[j-h];j-=h;
                    }
                    a[j]=key;
                }
            }
            for(int i=0;i<H;i++) for(int j=H;j<N;j++) assert(a[i]<a[j]);
            ++words;
        } while(std::next_permutation(word.begin(),word.end()));
        std::cout<<"{\"m\":"<<m<<",\"H\":"<<H<<",\"words\":"<<words
                 <<",\"movesSum\":"<<moves<<",\"rankCreditSums\":[";
        for(int r=0;r<N;r++) std::cout<<(r?",":"")<<credits[r];
        std::cout<<"]}"<<std::endl;
    }
}
