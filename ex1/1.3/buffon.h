#include <iostream>
#include <fstream>
#include <vector>
#include <string>
#include <cmath>
#include <numbers>
#include <iomanip>
#include "gplot++.h"
#include "random.h"

using namespace std;

// file of functions for the simulation of buffon experiment

double mc_Pi(Random&, int);                                                // evaluation of PI by accept-reject
double Pi_Buffon(Random&, int, double, double);                            // effective average of a signle block for Buffon's experiment
vector<double> ave_buffon( int, int, Random&, double, double);             // function which fills a vector with the averages of each block
vector<double> ave2(vector<double> );                                      // computation of the square of the average for each block
double error(vector<double>, vector<double>, int);                         // computation of error for progressive average
vector<double> sum_prog(vector<double>);                                   // building effective progressive average for data block
vector<double> sigmas(vector<double>, vector<double>);                     // creation of vetore of sigmas with blocking method

// Accept-Reject to compute Pi-value by MC
double mc_Pi(Random& rnd, int N) {
   double count = 0;
   for(int j = 0; j < N; j++) {
      double x = 2*rnd.Rannyu() - 1;
      double y = 2*rnd.Rannyu() - 1;
      if(x*x + y*y <= 1) count++;
   }
   return 4 * count/N;
}

// Buffon function to compute Pi-value
double Pi_Buffon(Random& rnd, int N, double d, double L){
   if(L > d) cout << "The model does not supports this relative lenghts" << endl;
   if(d - L > 100) cout << "The model is not valide for these proportions" << endl;
   //double Pi_mc = mc_Pi(rnd, 100000);
   double hit = 0;
   for(int i = 0; i < N; i++) {
      //double theta = rnd.Rannyu()*Pi_mc/2;
      double xm = rnd.Rannyu()*(d/2);
      double y, z, r;
      do {
         y = rnd.Rannyu(-1,1);
         z = rnd.Rannyu(-1,1);
         r = sqrt(y*y +z*z);
      } while(r > 1);
      double sintheta = fabs(y)/r;
      if(xm <= (L/2)*sintheta) hit++;
   }
   double P = (double)hit/(double)N;
   double simulated_Pi = (2*L)/(P*d);
   return simulated_Pi;
}

// -- Datablcoking by functions organization
// Computation of average for N blocks
vector<double> ave_buffon(int N, int blocks, Random& rnd, double d, double L) {
   vector<double> ave(blocks);
   int dim = N/blocks;
   for(int i = 0; i < blocks; i++) {
      ave[i] = Pi_Buffon(rnd, dim, d, L);
      }
   return ave;
}

// Computation of average of squared data
vector <double> ave2(vector<double> ave) {
   vector<double> ave2(ave.size());
   for(int i = 0; i < ave.size(); i++) {
      ave2[i] = ave[i]*ave[i];
   }
   return ave2;
}

// Error computation
double error(vector<double> AV1, vector<double> AV2, int n) {
   if (n == 0) {return 0;}
   double variance = AV2[n] - (AV1[n] * AV1[n]);
   if (variance < 0) variance = 0; return sqrt(variance / n); 
}

// construction of progressive average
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

// construction of uncertaintes vector
vector<double> sigmas(vector<double> sum_prog, vector<double> sum_prog_square) {
   vector<double> err_prog(sum_prog.size());
   for(int i = 0; i < sum_prog.size(); i++) {
      err_prog[i] = error(sum_prog, sum_prog_square, i);
   }
   return err_prog;
}