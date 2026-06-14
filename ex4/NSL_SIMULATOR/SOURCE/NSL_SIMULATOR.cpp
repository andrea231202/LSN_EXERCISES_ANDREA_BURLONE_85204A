#include <iostream>
#include "system.h"

using namespace std;

int main (int argc, char *argv[]){

  int nconf = 1;
  
  System SYS; 
  SYS.initialize_delta_half(); 
  SYS.initialize_properties();
  if(SYS.get_restart() == 1) {
    SYS.reverse_velocities();
  }
  SYS.block_reset(0);

  for(int i=0; i < SYS.get_nbl(); i++){ 
    for(int j=0; j < SYS.get_nsteps(); j++){ 
      SYS.step();
      SYS.measure();
      if(j%100 == 0){
        SYS.write_XYZ(nconf); 
        nconf++;
      }
    }
    SYS.averages(i+1);
    SYS.block_reset(i+1);
  }
  SYS.finalize();

  return 0;
}