#include <iostream>
#include "random.h"
#include "metropolis.h"

using namespace std;

int main() {

    Random rnd;
    rnd.initialize(rnd);

    Metropolis vmc(rnd);

    vmc.initialize();

    vmc.simulated_annealing();

    vmc.reset_counters();

    vmc.block_averaging("final_energy.dat");

    ofstream psi_out("RESULTS/positions.dat");
    for(int i = 0; i < 10000; i++) vmc.step();
    for(int i = 0; i < 100000; i++) {
        vmc.step(); 
        psi_out << vmc.get_position()(0) << "\n";
    }

    psi_out.close();

    rnd.finalize(rnd);

    return 0;
}