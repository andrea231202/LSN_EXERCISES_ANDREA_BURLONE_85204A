#pragma once

#include <iostream>
#include <cmath>
#include <vector>
#include <string>
#include <fstream>

using namespace std;

class DataBlock {

    protected:

        int n, m, l;                                    // parameters of datablocking
        vector<double> sum_prog, err_prog;              // vectors for data blocking
        
        double error(vector<double> AV1, vector<double> AV2, int n) {
            if (n == 0) {return 0;}
            double variance = AV2[n] - (AV1[n] * AV1[n]);
            if (variance < 0) variance = 0; return sqrt(variance / n); 
        }
    
    public: 

        DataBlock() : n{}, m{}, l{} {}
        DataBlock(int N, int M) 
                    : n{N}, m{M}, l{N/M}, sum_prog(M, 0.0), err_prog(M, 0.0) {}
        ~DataBlock() {}
        
        virtual double average_block() = 0;             // function to be implemented in derived class for specific problems

        void to_jupyter(string namefile);               // function which sends results to jupyter to be analyzed

        void central_limit(string namefile);            // center of datablocking to reduce uncertaintes


};

void DataBlock :: to_jupyter(string namefile) {

    string folder = "../RESULTS/";

    ofstream out(folder + namefile + ".dat");
    for(int i = 0; i < m; i++) {
        out << i << " " << sum_prog[i] << " " << err_prog[i] << endl;
    }

    out.close();

}

void DataBlock :: central_limit(string namefile) {

    sum_prog.resize(m);
    err_prog.resize(m);
    vector<double> ave(m), ave2(m), sum2_prog(m);
    double sum = 0, sum2 = 0;

    for(int i = 0; i < m; i++) {

        ave[i] = average_block();
        ave2[i] = ave[i]*ave[i];

        sum += ave[i];
        sum2 += ave2[i];

        sum_prog[i] = sum / (i+1);
        sum2_prog[i] = sum2 / (i+1);
        err_prog[i] = error(sum_prog, sum2_prog, i );
    }

    to_jupyter(namefile);
}

