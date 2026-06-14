#include <iostream>
#include <fstream>
#include <string>
#include <cmath>
#include <vector>
#include <cstdlib>
#include <numbers>
#include <iomanip>
#include "random.h"
#include "analysis.h"
#include "metropolis.h"
#include <armadillo>

using namespace std;
using namespace arma;

int main (int argc, char *argv[]){

   Random rnd;
   rnd.Initialize();

   HidrogenOrbitals Hydr(rnd);
   Hydr.initialize();
   for(int i = 0; i < Hydr.get_nstep(); i++){
      Hydr.step();
   }
   Hydr.print_data();

   rnd.SaveSeed();
   return 0;
}