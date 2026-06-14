#include "population.h"
#include "individual.h"
#include <iostream>
#include <cmath>
#include <string>
#include <fstream>
#include <iomanip>
#include <armadillo>
#include <cstdlib>
#include "random.h"

using namespace std;
using namespace arma;

void print_progress(int, int);

int main (int argc, char *argv[]){

    Random rnd;
    rnd.initialize(rnd);
    Population pop(rnd);
    cout << "> ---- initialization of the system ----" << endl;
    pop.initialize_system();
    cout << "---- system initialized ---- < " << endl;

    cout << ">---- starting GA ----" << endl;
    for(int gen = 0; gen < pop.get_steps(); gen++){

        print_progress(gen + 1, pop.get_steps());
        
        pop.step_cross_population();
    
        pop.step_mutation();

        pop.population_ordering();

        pop.print_population(gen);

    }
    
    cout << "---- GA concluded ----<" << endl;



    return 0;
}



void print_progress(int current, int total) {
    int barWidth = 70;
    float progress = (float)current / total;

    cout << "[";
    int pos = barWidth * progress;
    for (int i = 0; i < barWidth; ++i) {
        if (i < pos) cout << "█";
        else if (i == pos) cout << ">";
        else cout << " ";
    }
    cout << "] " << int(progress * 100.0) << " %\r";
    cout.flush();
}