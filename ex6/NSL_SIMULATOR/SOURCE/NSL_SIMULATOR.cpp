
#include <iostream>
#include "system.h"

using namespace std;


int main (int argc, char *argv[]){

  int nconf = 1;
  System SYS; //declaration of the object Stsitem of class system
  
  SYS.initialize(); //call of initialize system
  SYS.initialize_properties();

  SYS.block_reset(0);

  for(int i=0; i < SYS.get_nbl(); i++){ //loop over blocks
    for(int j=0; j < SYS.get_nsteps(); j++){ //loop over steps in a block
      SYS.step(); //in this case it flips the spin accepted by metropolis
      SYS.measure();
    }
    SYS.tune_delta(i);
    SYS.averages(i+1);
    SYS.block_reset(i+1);
  }

  SYS.finalize();

  return 0;
}





