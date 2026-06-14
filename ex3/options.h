 #pragma once

#include "datablock.h"
#include "random.h"


using namespace std;

// class implementation of the average of a single block derived from datablocking

class Options : public DataBlock {
    protected:
        double S_0, T, K, r, sigma;
        int n, m;
        Random& rnd;
        int n_step;
        string option_type, alghoritm;

    public:
        Options(int N, int M, int n_passi, double s0, double t, double k, double R, double sig, Random& RND, string opt, string method )
         :DataBlock(N, M),
          n{N}, m{M}, n_step{n_passi}, S_0{s0}, T{t}, K{k}, r{R}, sigma{sig}, rnd{RND}, option_type{opt}, alghoritm{method} {}
        ~Options() {}

        virtual double average_block() override {
            int L = n/m;
            // analytic resolution of the behaviour of option call/put
            if( alghoritm == "analytic" ) {
                double option = 0;
                for(int i{0}; i < L; i++){
                    double Z = rnd.Gauss(0, 1);
                    double S = S_0* exp((r - sigma*sigma*0.5)*T + sigma*Z*sqrt(T));
                    if( option_type == "call") option += exp(-r*T)*fmax(0, S - K);
                    if( option_type == "put") option += exp(-r*T)*fmax(0, K - S);
                }
                return option/L;
            }
            // numerical resolution of the behaviour of option call/put
            if( alghoritm == "numerical" ) {
                vector<double> option(L, 0.0);
                double step = T/n_step;
                for(int i = 0; i < L; i++) {
                    double S = S_0;
                    for(int j = 0; j < n_step; j++) {
                        double Z = rnd.Gauss(0, 1);
                        S = S * exp((r - sigma*sigma*0.5)*step + sigma*Z*sqrt(step));
                    }
                    double Option_final = 0;
                    if(option_type == "call") Option_final = exp(-r*T) * fmax(0, S - K);
                    if(option_type == "put") Option_final = exp(-r*T) * fmax(0, K - S);
                    option[i] = Option_final;
                }
                double Opts = 0;
                for(int i = 0; i < L; i++) {
                    Opts += option[i];
                }
                return Opts/L;
            }
        }
};