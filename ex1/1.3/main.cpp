

#include <iostream>
#include <fstream>
#include <vector>
#include <string>
#include <cmath>
#include <numbers>
#include <iomanip>
#include "gplot++.h"
#include "random.h"
#include "buffon.h"

using namespace std;

int main (int argc, char *argv[]){

   Random rnd;
   rnd.Initialize();

   // -- Buffon's experiment parameters
   int N = 10000000; // total number of steps
   int M = 100; // number of blocks
   double d = 9; // distance between two barrs
   double L = 3; // length of sticks
   // -- Computing Pi_value
   double Pi_simulated = Pi_Buffon(rnd, N, d, L); 
   cout << "Pi value simulated: " << Pi_simulated << endl;
   
   // -- datablocking for Buffon experiment to reduce uncertaintes
   vector<double>average = ave_buffon(N, M, rnd, d, L);
   vector<double>average_square = ave2(average);
   vector<double> sum = sum_prog(average);
   vector<double> sum2 = sum_prog(average_square);
   vector<double> error = sigmas(sum, sum2);
   
   ofstream out("../RESULTS/buffon.dat");
   for(int i = 0; i < sum.size(); i++) {
      out << setw(12) << i
          << setw(12) << average[i]
          << setw(12) << sum[i] 
          << setw(12) << error[i] << endl;
   }
   out.close();
   
   rnd.SaveSeed();
   return 0;
}



