#pragma once

#include "random.h"
#include <armadillo>
#include <iomanip>
#include <cmath>
#include <algorithm>
#include "individual.h"

using namespace std;
using namespace arma;


// MC class ----------------------------------------------------------
class Metropolis {

    protected:
        // random generator
        Random& _rnd;
        // parameters for metropoli's algorithm
        int _dim;                                               // space dimension
        Individual _path;                                       // vector wich follows metropoli's steps
        //double _delta;                                          // dimension of step of metropolis algorithm
        double _beta;                                           // inverse temperature
        int _index;                                             // components of individual
        int _T_type;                                            // probability transition
        // counters and variable of metropolis
        double _acceptance = 0.0;                               // accepatance of metropolis
        double _alpha = 0.0;                                    // ratio value assignement
        int _accepted = 0;                                      // counter of accepted steps
        int _counts = 0;                                        // default counter
        
        double _prob_perm, _prob_shift, _prob_inv, _prob_m_perm;

        int _nsteps_local, _trials;
        double _t_max, _t_min;


    public:
        Metropolis(Random& rnd) : _rnd(rnd), _path(rnd) {}    // construvtor of metropolis
        ~Metropolis() {}                                        // destructor of metropolis
                         
        void initialize(); 
        void set_temperature(double T);                                     // initialization of the system
        bool step(); 
        int get_steps() { return _nsteps_local; }                                          // step of metropolis
        
        void reset_counters();                                  // function wich restart counters

        double get_beta() { return _beta; }
        Individual& get_path() { return _path; }
        void set_path(const ivec& v) { _path.set_individual(v); }
        int get_ncities() { return _path.get_ncities(); }

        int get_trials() { return _trials; }
        double get_t_max() { return _t_max; }
        double get_t_min() { return _t_min; }
    };


void Metropolis::initialize() {

    _path.set_map();
    _path.set_individual(0);
    ifstream input_metro("INPUT/input.metro");
    string property_metro;
    while(input_metro >> property_metro) {
       if (property_metro == "MUTATION_PROB"){
             input_metro >> _prob_perm >> _prob_shift >> _prob_m_perm >> _prob_inv;
        }
        else if (property_metro == "NSTEPS") input_metro >> _nsteps_local;
        else if (property_metro == "T_MAX") input_metro >> _t_max;
        else if (property_metro == "T_MIN") input_metro >> _t_min;
        else if (property_metro == "TRIALS") input_metro >> _trials;
        else if (property_metro == "ENDINPUT") break;
    }
    input_metro.close();
     ofstream out("RESULTS/map.dat"); 
    for(int i = 0; i < _path.get_ncities(); i++){
        out << setw(15) << _path.get_cities()(i).__index
            << setw(15) << _path.get_cities()(i).__x
            << setw(15) << _path.get_cities()(i).__y << endl;
    }
    out.close();
}

void Metropolis :: set_temperature(double T){
    _beta = 1/T;
}

bool Metropolis :: step() {
    
    _counts++;
    Individual next_path = _path;
    
    if(_rnd.Rannyu() < _prob_perm) next_path.pair_permutation();
    if(_rnd.Rannyu() < _prob_shift) next_path.shift_n();
    if(_rnd.Rannyu() < _prob_m_perm) next_path.m_permutation();
    if(_rnd.Rannyu() < _prob_inv) next_path.m_inversion();
    

    double L_old = _path.path_length();
    double L_new = next_path.path_length();

    double p = exp(-_beta*(L_new - L_old));
    double alpha = min(1.0 , p);

    if(_rnd.Rannyu() < alpha){
        _path = next_path;
        _accepted++;
        _acceptance = (double)_accepted / _counts;
        return true;
    }
    _acceptance = (double)_accepted / _counts;
    return false;
}

void Metropolis :: reset_counters() {
    _accepted = 0;
    _counts = 0;
}


