#pragma once

#include <iostream>
#include <cmath>
#include <armadillo>
#include <fstream>
#include <iomanip>
#include <numbers>
#include "individual.h"


using namespace std;
using namespace arma;

// population class -----------------------------------------------
class Population {

    protected:

        arma::field<Individual> _population;
        int _n_individuals;
        Random& _rnd;
        double _prob_cross;
        vec _prob_mutation;
        int _start;
        double _p;

        int _steps;
    
    public:

        Population(Random& rnd) : _rnd(rnd) {}                  // constructo

        void set_population();                                  // setting of initial population;
        void population_ordering();                             // orders the population by length of path
        void print_population(int index);                       //function to print population at each step of GA
        void print_averaging(ifstream& in);
        void initialize_system();                               // initialization of system with setting map and setting all individual
        int get_steps();                                        // returns step of genetic algorithm

        void cross_over(Individual &son1, Individual &son2);    // operation of single crossover
                       
        void step_cross_population();                           // action of crossover of all population till all population is rinnovated
        void step_mutation();                                   // action of mutation on all individuals of the rinnovated population
};


// 1. FUNCTIONS TO INITIALIZE POPULATION
void Population::set_population(){
    for(int i = 0; i < _n_individuals; i++){
        _population(i).set_individual(_start); 
    }
}

void Population :: population_ordering(){
    for(int i = 0; i < _n_individuals; i++) {
        _population(i).path_length();
    }

    for(int i = 0; i < _n_individuals; i++) {
        for(int j = i + 1; j < _n_individuals; j++){
            if (_population(j).get_length() < _population(i).get_length()) {
                Individual first = _population(i);
                _population(i) = _population(j);
                _population(j) = first;

            }
        }
    }

}

void Population :: print_population(int i){
    ofstream out("RESULTS/GENERATIONS/generation_" + to_string(i) +".dat");
    for(int i = 0; i < _n_individuals; i++){
        out << i << ":     " << _population(i).get_length() << "        ";
        for(int j = 0; j < _population(i).get_ncities(); j++){
            out << _population(i).get_component(j) << "   ";
        }
        out << endl;
    }
}


// 2. FUNCTION TO INITIALIZE SYSTEM
void Population :: initialize_system(){
    ifstream input("INPUT/input.dat");
    string property;
    int n_cities, shape;
    double dimension;
    _prob_mutation.set_size(4);
    while(input >> property){
        if( property == "CITIES") input >> n_cities;
        else if(property == "SHAPE") input >> shape;
        else if(property == "INDIVIDUALS"){
            input >> _n_individuals;
            if(_n_individuals%2 != 0) _n_individuals -= 1;
        }
        else if(property == "EXPONENT") input >> _p;
        else if(property == "PROBABILITY_MUTATION") {
            for(int i = 0; i < 4; i++) input >> _prob_mutation(i);
        }
        else if(property == "PROBABILITY_CROSS") input >> _prob_cross;
        else if(property =="STARTING") input >> _start;
        else if(property =="STEPS") input >> _steps;
        else if(property =="DIMENSION") input >> dimension;
        else if(property == "ENDINPUT") break;
    }
    input.close();
    if(_start > n_cities - 1) _start = 0;
    _population.set_size(_n_individuals);
    for(int i = 0; i < _n_individuals; i++){
        _population(i) = Individual(&_rnd);
        _population(i).set_ncities(n_cities);
        _population(i).set_shape(shape);
        _population(i).set_r(dimension);
        _population(i).set_starter(_start);
    }
    _population(0).set_map();
    ofstream out("RESULTS/map.dat"); 
    for(int i = 0; i < _population(0).get_ncities(); i++){
        out << setw(15) << _population(0).get_cities()(i).__index
            << setw(15) << _population(0).get_cities()(i).__x
            << setw(15) << _population(0).get_cities()(i).__y << endl;
    }
    out.close();
    for(int i = 1; i < _n_individuals; i++){
        _population(i).set_map_from(_population(0));
    }
    set_population();
    population_ordering();
    print_population(-1);
}

int Population :: get_steps(){
    return _steps;
}


// 3. FUNCTION OF CROSSOVER
void Population::cross_over(Individual &son1, Individual &son2) {

    int n = son1.get_ncities();
    int cut = (int)_rnd.Rannyu(1, n-1);

    ivec v1 = son1.get_individual();
    ivec v2 = son2.get_individual();
    ivec f1 = v1;
    ivec f2 = v2;

    int k1 = cut, k2 = cut;

    for(int i = 0; i < n; i++) {
        bool found1 = false;
        for(int j = 0; j < cut; j++) if(v2(i) == f1(j)) found1 = true;
        if(!found1) {
            f1(k1) = v2(i);
            k1++;
        }

        bool found2 = false;
        for(int j = 0; j < cut; j++) if(v1(i) == f2(j)) found2 = true;
        if(!found2) {
            f2(k2) = v1(i);
            k2++;
        }
    }

    son1.set_individual(f1);
    son2.set_individual(f2);
}


// 4. STEP FUNCTIONS: does this function do cross over with 
void Population::step_cross_population() {

    if (_n_individuals < 2) return; 

    arma::field<Individual> new_population(_n_individuals);
    int n_cities = _population(0).get_ncities();
    new_population(0) = _population(0); 

    for (int n = 1; n < _n_individuals; n += 2) {
        int mother = (int)((_n_individuals - 1) * pow(_rnd.Rannyu(), _p)) + 1;
        if (mother >= _n_individuals) mother = _n_individuals - 1;

        int father;
        
        do {
            father = (int)((_n_individuals - 1) * pow(_rnd.Rannyu(), _p)) + 1;
            if (father >= _n_individuals) father = _n_individuals - 1;
        } while (mother == father);

        Individual son1 = _population(mother);
        Individual son2 = _population(father);

        if (_rnd.Rannyu() < _prob_cross) {

            int cut = (int)_rnd.Rannyu(1, n_cities - 1);

            ivec v1 = son1.get_individual();
            ivec v2 = son2.get_individual();
            ivec f1 = v1;
            ivec f2 = v2;

            int k1 = cut, k2 = cut;

            for(int i = 0; i < n_cities; i++) {
                bool found1 = false;
                for(int j = 0; j < cut; j++) if(v2(i) == f1(j)) found1 = true;
                if(!found1) {
                    f1(k1) = v2(i);
                    k1++;
                }

                bool found2 = false;
                for(int j = 0; j < cut; j++) if(v1(i) == f2(j)) found2 = true;
                if(!found2) {
                    f2(k2) = v1(i);
                    k2++;
                }
            }

            son1.set_individual(f1);
            son2.set_individual(f2);
        }

        new_population(n) = son1;
        if (n + 1 < _n_individuals) new_population(n + 1) = son2;
    }

    _population = new_population;
}

void Population::step_mutation() {
    for(int i = 0; i < _n_individuals; i++) {
        if(i == 0) continue;
        if(_rnd.Rannyu() < _prob_mutation(0)) {
            Individual backup = _population(i);
            bool ok = false;
            while(!ok) {
                _population(i) = backup;
                _population(i).shift_n();
                if(_population(i).check()) ok = true;
            }
        }
        if(_rnd.Rannyu() < _prob_mutation(1)) {
            Individual backup = _population(i);
            bool ok = false;
            while(!ok) {
                _population(i) = backup;
                _population(i).m_permutation();
                if(_population(i).check()) ok = true;
            }
        }
        if(_rnd.Rannyu() < _prob_mutation(2)) {
            Individual backup = _population(i);
            bool ok = false;
            while(!ok) {
                _population(i) = backup;
                _population(i).m_inversion();
                if(_population(i).check()) ok = true;
            }
        }
        if(_rnd.Rannyu() < _prob_mutation(3)) {
            Individual backup = _population(i);
            bool ok = false;
            while(!ok) {
                _population(i) = backup;
                _population(i).m_permutation();
                if(_population(i).check()) ok = true;
            }
        }
    }
}

