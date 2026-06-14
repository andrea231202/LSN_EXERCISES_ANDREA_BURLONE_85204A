#include <iostream>
#include <fstream>
#include <string>
#include <cmath>
#include <vector>
#include "random.h"
#include "datablock.h"
#include "options.h"
#include "analysis.h"


using namespace std;

//Commented code uses functions of file analysis.h, the actual code inports class Options and DataBlock
//double option_analytics(int, Random&, double, double, double, double, double,  string);
//double option_approx(int, int, Random&, double, double, double, double, double, string);
 
int main (int argc, char *argv[]){

   Random rnd;
   rnd.Initialize();

   //Black-Scholes
   double S_0 = 100;//initial cost
   double T = 1;//final time
   double K = 100;//obey cost
   double r = 0.1;//growth rate
   double sigma = 0.25;//volatility
   
   int n = 10000;//simulations total numbermof step
   int n_step = 100;// number of steps for block
   int M = 100;// number of blocks of simulation


   Options opt_call_analyitic(n, M, n_step, S_0, T, K, r, sigma, rnd,  "call", "analytic" ); //declaretion of Options object to the computation of datablock
   opt_call_analyitic.central_limit("call_analytic"); //run of datablocking for computing options
   Options opt_put_analytic(n, M, n_step, S_0, T, K, r, sigma, rnd,  "put", "analytic" );
   opt_put_analytic.central_limit("put_analytic");
   Options opt_call_numerical(n, M, n_step, S_0, T, K, r, sigma, rnd,  "call", "numerical" );
   opt_call_numerical.central_limit("call_numerical");
   Options opt_put_numerical(n, M, n_step, S_0, T, K, r, sigma, rnd,  "put", "numerical" );
   opt_put_numerical.central_limit("put_numerical");

   rnd.SaveSeed();
   return 0;
}


