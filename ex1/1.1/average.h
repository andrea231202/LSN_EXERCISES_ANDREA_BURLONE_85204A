#pragma once

#include "datablock.h"
#include "random.h"
#include <vector>
#include <iostream>

using namespace std;

class Average : public DataBlock {
    protected:
        int n, m;                                                      // parameters of datablocking
        double true_value_ave, true_value_sigma;                       // true values of computed quantities
        Random& rnd;                                                   // random generator
        string type;                                                   // flag for computation type
        int M1 = 100;                                                  // number of bins for cumulative function

    public:

        Average(int N, int M, Random& RND, string object, double true_ave, double true_sigma)
         : DataBlock(N, M),
          n{N}, m{M}, rnd{RND}, type{object}, true_value_ave{true_ave}, true_value_sigma{true_sigma} {}
        
        ~Average() {}

        virtual double average_block() override;                        // function with the specific implementation of the computation of the average of a single block
        void cumulative();                                              // evaluation of cumulative function (histogram)
};

double Average :: average_block() {

    int L = n / m;
    double sum = 0.0;

    if(type == "average") {
        for(int j = 0; j < L; j++) {
            sum += rnd.Rannyu();
        }
        double ave = sum / L;
        return ave - true_value_ave;
    }

    if(type == "sigma") {
        for(int j = 0; j < L; j++) {
            double r{rnd.Rannyu()};
            sum += (r - 0.5) * (r - 0.5);
        }
        double sigma = sum / L;
        return sigma - true_value_sigma;
    }

    return 0.0;
}

void Average :: cumulative() {

    int expected_elements_per_bin = 100; 
    int M1_bins = 100;     
    int n_throws = 10000;   
    int n1_blocks = 100;     
    
    vector<double> chi(n1_blocks, 0.0);
    
    for(int i = 0; i < n1_blocks; i++) {
        vector<int> counts(M1_bins, 0);
        
        for(int j = 0; j < n_throws; j++) {
            double r = rnd.Rannyu();
            int k = r * M1_bins;
            if(k == M1_bins) k = M1_bins - 1;
            counts[k]++;
        }
        
        double sum = 0.0;
        for(int l = 0; l < M1_bins; l++) {
            double diff = counts[l] - expected_elements_per_bin;
            sum += (diff * diff) / expected_elements_per_bin;
        }
        chi[i] = sum;
    }
    
    ofstream out("../RESULTS/cumulative.dat");
    for (int i = 0; i < n1_blocks; i++) {
        out << chi[i] << endl;
    }
    out.close();
    }