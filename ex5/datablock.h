#pragma once

#include <iostream>
#include <cmath>
#include <vector>
#include <string>
#include <fstream>
#include <armadillo>
#include <iomanip>

using namespace std;
using namespace arma;

class DataBlock {
    protected:

        int n, m, l;//number of steps, number of blocks end length of the blocks
        vec sum_prog, err_prog; //vector of progressive sum and progressive error
        double error(vec AV1, vec AV2, int n) { //method to compute error
            if (n == 0) {return 0;}
            double variance = AV2(n) - (AV1(n) * AV1(n));
            if (variance < 0) variance = 0; return sqrt(variance / n); 
        }
    
    public: 

        DataBlock() : n{}, m{}, l{} {}
        DataBlock(int N, int M) 
                    : n{N}, m{M}, l{N/M} {
                        sum_prog.set_size(M);
                        sum_prog.fill(0.0);
                        err_prog.set_size(M);
                        err_prog.fill(0.0);
                    }

        ~DataBlock() {}
        
        virtual double average_block(int i) = 0; // Virtual metod to compute the average of the i block

        void to_jupyter(string namefile) { //method to create output files in results directory
            string folder = "RESULTS/";
            ofstream out(folder + namefile + ".dat");
            for(int i = 0; i < m; i++) {
                out << setw(12) << i
                    << setw(12) << sum_prog(i) 
                    << setw(12) << err_prog(i) << endl;
            }
            out.close();
        }

        void distribution(string filename, string flag) {
            ofstream out;
                out.open("results/"+filename+".dat", ios::app);
                for(int i = 0; i < m; i++) {
                    ifstream in;
                    in.open("results/blocks_" +flag+ "/block" +to_string(i)+ ".xyz");
                    for(int j = 0; j < l; j++) {
                        double x, y, z, useless;
                        in >> useless >> x >> y >> z;
                        out << setw(20) << x
                            << setw(20) << y
                            << setw(20) << z << endl;
                    }
                    in.close();
                } 
            out.close();
        } 
        
        void clean_file(string filename) {
            ofstream out(filename, ios::out | ios::trunc);
            if (out.is_open()) {
                out.close();
            } else {
            cerr << "Error: Could not open or create the file." << endl;
            }
        }

        void central_limit(string namefile) { //core of data blocking
            vec ave(m, fill::zeros);
            vec ave2(m, fill::zeros);
            vec sum2_prog(m, fill::zeros);
            double sum = 0, sum2 = 0;
            
            for(int i = 0; i < m; i++) {
                
                ave(i) = average_block(i);
                ave2(i) = ave(i)*ave(i);
                sum += ave(i);
                sum2 += ave2(i);
                
                sum_prog(i) = sum / (i+1);
                
                sum2_prog(i) = sum2 / (i+1);
                err_prog(i) = error(sum_prog, sum2_prog, i );
            }
            to_jupyter(namefile);
        }


};