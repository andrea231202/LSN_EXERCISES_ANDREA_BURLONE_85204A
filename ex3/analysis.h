#include <iostream>
#include <fstream>
#include <string>
#include <cmath>
#include <vector>
#include "random.h"
#include "datablock.h"
#include "options.h"

using namespace std;

vector<double> ave2(vector<double> );
double error(vector<double>, vector<double>, int);
vector<double> sum_prog(vector<double>);
vector<double> sigmas(vector<double>, vector<double>);
void to_analysis(vector<double>, string);

//Creation of vector of square averages of dimension number of blocks
vector <double> ave2(vector<double> ave) {
   vector<double> ave2(ave.size());
   for(int i = 0; i < ave.size(); i++) {
      ave2[i] = ave[i]*ave[i];
   }
   return ave2;
}

//Computation of errors(standard deviation)
double error(vector<double> AV1, vector<double> AV2, int n) {
   if (n == 0) {return 0;}
   double variance = AV2[n] - (AV1[n] * AV1[n]);
   if (variance < 0) variance = 0; return sqrt(variance / n); 
}

//cretion of vector of progressive averages of dimension number of blocks
vector<double> sum_prog(vector<double> ave) {
   vector<double> sum_prog(ave.size());
   for(int i = 0; i < ave.size(); i++) {
      for(int j = 0; j <= i; j++) {
         sum_prog[i] += ave[j];
      }
      sum_prog[i] /= (i + 1);
   }
   return sum_prog;
}

//Creation of vector of errors of dimension number of blocks
vector<double> sigmas(vector<double> sum_prog, vector<double> sum_prog_square) {
   vector<double> err_prog(sum_prog.size());
   for(int i = 0; i < sum_prog.size(); i++) {
      err_prog[i] = error(sum_prog, sum_prog_square, i);
   }
   return err_prog;
}

//Creation of files results.dat with step, average, sigma
void to_analysis(vector<double>ave, string title) {

   vector<double> ave_square = ave2(ave);
   vector<double> prog = sum_prog(ave);
   vector<double> prog_square = sum_prog(ave_square);
   vector<double> errors = sigmas(prog, prog_square);

   string folder = "results/";
   ofstream out(folder + title + ".dat");
   for(int i = 0; i < ave.size(); i++) {
      out << i + 1 << " " << prog[i] << " " << errors[i] << endl;
   }
   out.close();
}

