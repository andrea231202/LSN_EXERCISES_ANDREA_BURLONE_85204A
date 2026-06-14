#pragma once

#include "datablock.h"
#include "random.h"
#include <armadillo>
#include <cmath>
#include <fstream>
#include <algorithm>

using namespace std;
using namespace arma;

class Metropolis : public DataBlock {
protected:
    Random& _rnd;

    int _dim;
    vec _pos;
    double _delta;

    int _accepted;
    int _counts;

    int _nsteps;
    int _nblocks;
    int _nsteps_eq;

    double _mu;
    double _sigma;

    bool _sa_mode;

    double _T;

    bool _flag_sa;
    double _T_init;
    int _steps_SA;
    double _cool;
    double _delta_SA;

    void set_params(double mu, double sigma);

    double psi(double x);
    double V(double x);
    double local_energy(const vec& x);

public:
    Metropolis(Random& rnd);

    void initialize();

    bool step();

    double prob_density(const vec& x);

    double average_block(int i) override;

    void reset_counters();

    vec get_position() const;

    void tune_delta(double target = 0.5);

    void set_sa_mode(bool mode);

    void simulated_annealing();

    double energy_VMC();
};




Metropolis::Metropolis(Random& rnd) : _rnd(rnd) {
    _dim = 1;
    _pos.set_size(1);
    _pos.zeros();
    _accepted = 0;
    _counts = 0;
}

void Metropolis::initialize() {
    ifstream in("INPUT/input.metro");

    string key;
    while (in >> key) {
        if (key == "DELTA") in >> _delta;
        else if (key == "STEPS") in >> _nsteps;
        else if (key == "BLOCKS") in >> _nblocks;
        else if (key == "STEPS_EQ") in >> _nsteps_eq;
        else if (key == "START_POS") in >> _pos(0);
        else if (key == "FLAG_SA") in >> _flag_sa;
        else if (key == "ENDINPUT") break;
    }

    if (_flag_sa == true){
        string key1;
        ifstream in1("INPUT/input.sa");
        while( in1 >> key1){
            if (key1 == "STEPS_SA") in1 >> _steps_SA;
            else if(key1 == "COOL") in1 >> _cool;
            else if(key1 == "TEMP") in1 >> _T_init;
            else if(key1 == "DELTA_SA") in1 >> _delta_SA;
            else if(key1 == "PARAMS") in1 >> _mu >> _sigma;
            else if(key1 == "ENDINPUT") break;
        }

    }

    initialize_datablock(_nsteps, _nblocks, _nsteps_eq);
}

void Metropolis::set_params(double mu, double sigma) {
    _mu = mu;
    _sigma = max(0.3, min(2.0, sigma));
}

bool Metropolis::step() {
    vec trial = _pos;
    trial(0) += _rnd.Rannyu(-_delta, _delta);

    double A = min(1.0, prob_density(trial) / prob_density(_pos));

    if (_rnd.Rannyu() < A) {
        _pos = trial;
        _accepted++;
    }

    _counts++;
    return true;
}

double Metropolis::psi(double x) {
    double s2 = _sigma * _sigma;

    return exp(-(x - _mu)*(x - _mu)/(2*s2))
         + exp(-(x + _mu)*(x + _mu)/(2*s2));
}

double Metropolis::prob_density(const vec& x) {
    double p = psi(x(0));
    return p * p;
}

double Metropolis::V(double x) {
    return x*x*x*x - 2.5*x*x;
}

double Metropolis::local_energy(const vec& x) {
    double xx = x(0);
    double s2 = _sigma * _sigma;

    double a = exp(-(xx - _mu)*(xx - _mu)/(2*s2));
    double b = exp(-(xx + _mu)*(xx + _mu)/(2*s2));

    double psi_val = a + b;

    double term =
        (((xx-_mu)*(xx-_mu)/s2 - 1)*a +
         ((xx+_mu)*(xx+_mu)/s2 - 1)*b) / (s2 * psi_val);

    return -0.5 * term + V(xx);
}

double Metropolis::energy_VMC() {

    vec backup = _pos;

    _pos(0) = 0.0;

    for (int i = 0; i < _nsteps_eq; i++) step();

    double sum = 0;

    for (int i = 0; i < _nsteps; i++) {
        step();
        sum += local_energy(_pos);
    }

    _pos = backup;

    return sum / _nsteps;
}

double Metropolis::average_block(int i) {
    if (i == 0) {
        for (int k = 0; k < _nsteps_eq; k++) step();
    }

    double sum = 0;
    int L = _nsteps / _nblocks;

    for (int k = 0; k < L; k++) {
        step();
        sum += local_energy(_pos);
    }

    return sum / L;
}

void Metropolis::simulated_annealing() {

    ofstream out("RESULTS/SA_results.dat");

    double T = _T_init;

    vec p(2);
    p(0) = _mu;
    p(1) = _sigma;

    set_params(p(0), p(1));
    double E_old = energy_VMC();

    while (T > 1e-3) {
        cout << "SA___ T: " << T << endl;
        for (int i = 0; i < _steps_SA; i++) {

            vec trial = p;

            trial(0) += _rnd.Rannyu(-_delta_SA, _delta_SA);
            trial(1) += _rnd.Rannyu(-_delta_SA, _delta_SA);

            set_params(trial(0), trial(1));
            double E_new = energy_VMC();

            double A = exp(-(E_new - E_old) / T);

            if (_rnd.Rannyu() < min(1.0, A)) {
                p = trial;
                E_old = E_new;
            }

            out << T << " " << p(0) << " " << p(1) << " " << E_old << "\n";
        }

        T *= _cool;
    }

    _mu = p(0);
    _sigma = p(1);

    set_params(_mu, _sigma);

    out.close();
}

void Metropolis::reset_counters() {
    _accepted = 0;
    _counts = 0;
}

vec Metropolis::get_position() const {
    return _pos;
}