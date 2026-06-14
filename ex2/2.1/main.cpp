

#include <iostream>
#include <fstream>
#include <string>
#include <vector>
#include <numbers>
#include <cmath>
#include <iomanip>
#include "gplot++.h"
#include "random.h"

using namespace std;


vector<double> ave2(vector<double> );                                // function which squares the avrage of each block
double error(vector<double>, vector<double>, int);                   // computation of error
vector<double> sum_prog(vector<double>);                             // creation of progressive average
vector<double> sigmas(vector<double>, vector<double>);               // computation of error for each block
void to_plot(vector<double>, vector<double>, string, double);        // creation of output file to be used for analysis
 
int main (int argc, char *argv[]){

   Random rnd;
   rnd.Initialize();

   for(int i=0; i<20; i++){
      cout << rnd.Rannyu() << endl;
   }

   double I = 1;
   int M = 1000000;
   int N = 100;
   double sum = 0;
   // ---- case of uniform montecarlo distribution
   for(int i = 0; i < M; i++ ) {
      double point = rnd.Rannyu();
      sum += (M_PI/2)*cos((M_PI/2)*point);
   }
   double Int = sum/M;
   cout << "Integration by Montecarlo Uniform mean: " << Int << endl;

   // ---- non uniform montecarlo case
   sum = 0;
   for(int i = 0; i < M; i++) {
      double r = rnd.Rannyu();
      double point = 1 - sqrt(1 - r);
      double f = (M_PI/2)*cos((M_PI/2)*point);
      double p = 2*(1 - point);
      sum += f/p;
   }
   double Int2 = sum/M;
   cout << "Integration by Montecarlo Importance mean: " << Int2 << endl;

   // ---- datablocking fo evaluation of simulated value witth reduced uncertaintes
   vector<double> ave_unif(N);
   vector<double> ave_nonunif(N);
   double dim = M/N;
   for(int i = 0; i < N; i++) {
      double sum_unif = 0;
      double sum_nonunif = 0;
      for(int j = 0; j < dim; j++) {
         double r = rnd.Rannyu();
         double f_unif = (M_PI/2)*cos((M_PI/2)*r);
         double point = 1 - sqrt(1 - r);
         double f_nonunif = (M_PI/2)*cos((M_PI/2)*point);
         double p = 2*(1 - point);
         sum_unif += f_unif;
         sum_nonunif += f_nonunif/p;
      }
      ave_unif[i] = sum_unif/dim;
      ave_nonunif[i] = sum_nonunif/dim;
   }

   vector<double> ave_unif2 = ave2(ave_unif);
   vector<double> ave_nonunif2 = ave2(ave_nonunif);
   vector<double> prog_unif = sum_prog(ave_unif);
   vector<double> prog_unif2 = sum_prog(ave_unif2);
   vector<double> prog_nonunif = sum_prog(ave_nonunif);
   vector<double> prog_nonunif2 = sum_prog(ave_nonunif2);
   vector<double> sigmas1 = sigmas(prog_unif, prog_unif2);
   vector<double> sigmas2 = sigmas(prog_nonunif, prog_nonunif2);

   // ---- creation of file to be analyzed
   to_plot(prog_unif, sigmas1, "MC_Unif", 0);
   to_plot(prog_nonunif, sigmas2, "MC_Non_Unif", 0);

   rnd.SaveSeed();
   return 0;
}



// implementation of function

vector <double> ave2(vector<double> ave) {
   vector<double> ave2(ave.size());
   for(int i = 0; i < ave.size(); i++) {
      ave2[i] = ave[i]*ave[i];
   }
   return ave2;
}

double error(vector<double> AV1, vector<double> AV2, int n) {
   if (n == 0) {return 0;}
   double variance = AV2[n] - (AV1[n] * AV1[n]);
   if (variance < 0) variance = 0; return sqrt(variance / n); 
}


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


vector<double> sigmas(vector<double> sum_prog, vector<double> sum_prog_square) {
   vector<double> err_prog(sum_prog.size());
   for(int i = 0; i < sum_prog.size(); i++) {
      err_prog[i] = error(sum_prog, sum_prog_square, i);
   }
   return err_prog;
}


void to_plot(vector<double> distr, vector<double> error, string filename, double center) {
   ofstream out("../RESULTS/" + filename + ".dat");
   for(int i = 0; i < distr.size(); i++){
      out << setw(15) << i
          << setw(15) << distr[i] - center
          << setw(15) << error[i] << endl;
   }
   out.close();
}




