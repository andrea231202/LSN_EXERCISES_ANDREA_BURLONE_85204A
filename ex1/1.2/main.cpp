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
#include <vector>
#include <string>
#include "gplot++.h"
#include "random.h"

using namespace std;

// function which computates data blocking to reduce uncertaintes
void central_limit(int, int, Random&, int);

int main (int argc, char *argv[]){
   // -- Initialization of random generator
   Random rnd;
   rnd.Initialize();

   // -- Parameter for analysis
   int M = 10000;
   
   // -- Number of data extracted
   vector<double> norm = {1,2,10,100};

   // -- Extraction of data to see effect of central limit
  for(int i = 0; i < norm.size(); i++) {
      central_limit(norm[i], M, rnd, 0); // uniform
      central_limit(norm[i], M, rnd, 1); // exponential
      central_limit(norm[i], M, rnd, 2); // cauchy-lorentz
   }
   
   rnd.SaveSeed();
   return 0;
}

// -- Function to create histograms for seeing effects of central limit theorem
void central_limit(int N, int n, Random& rnd, int select) {
   
   vector<double> freq(n);
   for(int i = 0; i < n; i++) {
      int count = 1;
      double sum = 0;
      while (count <= N) {
         if (select == 0) sum += rnd.Rannyu();
         if (select == 1) sum += rnd.Exponential(1.);
         if (select == 2) sum += rnd.Cauchy(0., 1.);
         count++;
      }
      freq[i] = sum/N;
   }

   string type;
   if (select == 0) type = "uniform";
   if (select == 1) type = "exponential";
   if (select == 2) type = "cauchy";
   ofstream out("../RESULTS/" + type +"_" + to_string(N) + ".dat");
   for(int i = 0; i < freq.size(); i++) {
      out << freq[i] << endl;
   }
}




