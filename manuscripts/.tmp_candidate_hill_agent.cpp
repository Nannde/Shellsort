#include <algorithm>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <random>
#include <vector>
using namespace std;

static vector<int> gaps(int n) {
    if (n == 128) return {92,88,63,45,44,20,16,12,9,6,4,3,2,1};
    if (n == 256) return {255,237,231,215,183,167,121,73,45,39,16,12,9,5,3,2,1};
    if (n == 512) return {333,243,237,186,118,94,84,70,45,26,24,20,18,16,15,6,4,3,2,1};
    if (n == 1024) return {828,703,594,545,412,335,164,151,106,101,99,44,35,25,21,15,10,9,6,4,3,2,1};
    abort();
}

static int cost_binary(vector<int> const& input, vector<int> const& gs, vector<int>* charges = nullptr) {
    vector<int> a = input;
    int total=0;
    if (charges) charges->clear();
    for (int g:gs) {
        int charge=0;
        for(int r=0;r<g;r++) {
            int zeros=0, ones=0, length=0;
            for(int i=r;i<(int)a.size();i+=g) {
                if(a[i]==0) {charge+=ones; zeros++;}
                else ones++;
                length++;
            }
            int index=0;
            for(int i=r;i<(int)a.size();i+=g) a[i]=(index++>=zeros);
        }
        total+=charge;
        if(charges) charges->push_back(charge);
    }
    return total;
}

static int cost_perm(vector<int> const& input, vector<int> const& gs, vector<int>* charges = nullptr) {
    vector<int> a = input;
    int total=0;
    if (charges) charges->clear();
    for (int g:gs) {
        int charge=0;
        for(int i=g;i<(int)a.size();i++) {
            int v=a[i], j=i;
            while(j>=g && a[j-g]>v) {a[j]=a[j-g];j-=g;charge++;}
            a[j]=v;
        }
        total+=charge;
        if(charges) charges->push_back(charge);
    }
    return total;
}

int main(int argc,char**argv) {
    int n=atoi(argv[1]), restarts=atoi(argv[2]), steps=atoi(argv[3]);
    bool binary=atoi(argv[4]);
    int density=argc>5?atoi(argv[5]):2;
    mt19937_64 gen(401341 + n*5 + binary);
    uniform_real_distribution<double> real(0.0,1.0);
    vector<int> gs=gaps(n), best_input, best_charges, initial_charges;
    int best=-1, initial_best=-1;
    auto cost=[&](vector<int> const& a,vector<int>* c=nullptr) {
        return binary?cost_binary(a,gs,c):cost_perm(a,gs,c);
    };
    for(int restart=0;restart<restarts;restart++) {
        vector<int>a(n);
        if(binary) {
            fill(a.begin()+n/density,a.end(),1);
        } else iota(a.begin(),a.end(),0);
        shuffle(a.begin(),a.end(),gen);
        int current=cost(a);
        initial_best=max(initial_best,current);
        if(current>best) {best=current;best_input=a;}
        for(int step=0;step<steps;step++) {
            int i,j;
            do {
                i=gen()%n;
                j=gen()%n;
            } while(i==j || (binary && a[i]==a[j]));
            swap(a[i],a[j]);
            int proposal=cost(a);
            double fraction=(double)step/steps;
            double T=(binary?10.0:25.0)*pow(0.01,fraction);
            if(proposal>=current || real(gen)<exp((proposal-current)/T)) current=proposal;
            else swap(a[i],a[j]);
            if(proposal>best) {best=proposal;best_input=a;}
        }
    }
    cost(best_input,&best_charges);
    cout << "n="<<n<<" binary="<<binary<<" density="<<density<<" restarts="<<restarts<<" steps="<<steps
         <<" initial="<<initial_best<<" best="<<best<<" ratio="<<(double)best/(n*log2(n))<<"\n";
    cout << "charges=";
    for(size_t k=0;k<gs.size();k++) cout<<gs[k]<<":"<<best_charges[k]<<" ";
    cout<<"\n";
}
