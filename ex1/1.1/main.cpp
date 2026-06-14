/****************************************************************
*****************************************************************
    _/    _/  _/_/_/  _/       Numerical Simulation Laboratory
   _/_/  _/ _/       _/       Physics Department
  _/  _/_/    _/    _/       Universita' degli Studi di Milano
 _/    _/       _/ _/       Prof. D.E. Galli
_/    _/  _/_/_/  _/_/_/_/ email: Davide.Galli@unimi.it
*****************************************************************
*****************************************************************/

#include <iostream>
#include <fstream>
#include <string>
#include <cmath>
#include <vector>
#include "random.h"
#include "gplot++.h"
#include "average.h"
#include "datablock.h"

using namespace std;

double error(vector<double> AV1, vector<double> AV2, int n) {
   if (n == 0) {return 0;}
   else {return sqrt((AV2[n] - AV1[n]*AV1[n])/n);}
}
 
int main (int argc, char *argv[]){

   Random rnd;
   rnd.Initialize();

   // Test of generation of 20 random numers from uniform (0, 1] distribution
   ofstream out("../RESULTS/test.dat");
   for(int i=0; i<20; i++){
      out << rnd.Rannyu() << endl;
   }
   out.close();

   // -- DataBlocking Parameters
   int M = 100000;
   int N = 100;
   int L{M/N};

   // -- Average test
   Average av(M, N, rnd, "average", 0.5, 1.0 / 12.0);
   av.central_limit("test_average");
   // -- Sigma test
   Average var(M, N, rnd, "sigma", 0.5, 1.0 / 12.0);
   var.central_limit("test_sigma");
   // Chi Cumulative Test
   var.cumulative();

   // -- Finalization of random generator
   rnd.SaveSeed();
   return 0;
}
