#pragma once

#include <iostream>
#include <cmath>
#include <string>
#include <fstream>
#include <armadillo>
#include <iomanip>

using namespace std;
using namespace arma;

// Data Block class ----------------------------------------------------------
class DataBlock {
    protected:
        int _n_steps_db;      
        int _n_blocks_db;     
        int _n_eq_db;         
        vec _sum_prog;     
        vec _err_prog;     
        double error(double av1, double av2, int n);

    public: 
        DataBlock() : _n_steps_db(), _n_blocks_db(), _n_eq_db() {}          // constructor of class DataBlock
        ~DataBlock()  {}                                                    // destructor of class Datablock

        void initialize_datablock(int n, int m, int n_eq);                  // function to call for assignement of parameters of datablock

        virtual double average_block(int i) = 0;                            // function wich calculate the average of a single block to be overrided
        void block_averaging(string namefile);                              // function wich compute average as a function of the number of blocks

        void to_file(string namefile);                                      // function to create datablock.dat
        double get_final_result() const;                                    // returns final value of the simulation
};


// Implementation of methods of class Datablock
void DataBlock::initialize_datablock(int n, int m, int n_eq) {
    
    _n_steps_db = n;
    _n_blocks_db = m;
    _n_eq_db = n_eq;
    _sum_prog.zeros(_n_blocks_db);
    _err_prog.zeros(_n_blocks_db);
}

double DataBlock::error(double av1, double av2, int n) {

    if (n == 0) return 0;
    double variance = av2 - (av1 * av1);
    if (variance < 0) variance = 0; 

    return sqrt(variance / n); 
}

void DataBlock::block_averaging(string namefile) {

    double cumulative_sum = 0;
    double cumulative_sum2 = 0;

    for(int i = 0; i < _n_blocks_db; i++) {
        double block_ave = average_block(i); 
        cumulative_sum += block_ave;
        cumulative_sum2 += block_ave * block_ave;
        double prog_ave = cumulative_sum / (i + 1);
        double prog_ave2 = cumulative_sum2 / (i + 1);
        _sum_prog(i) = prog_ave;
        _err_prog(i) = error(prog_ave, prog_ave2, i);
    }

    to_file(namefile);
}

void DataBlock::to_file(string namefile) {

    string folder = "RESULTS/";
    ofstream out(folder + namefile);

    for(int i = 0; i < _n_blocks_db; i++) {
        out << setw(12) << i + 1
            << setw(18) << setprecision(8) << _sum_prog(i) 
            << setw(18) << setprecision(8) << _err_prog(i) << endl;
    }
    out.close();
}

double DataBlock::get_final_result() const { return _sum_prog(_n_blocks_db - 1); }