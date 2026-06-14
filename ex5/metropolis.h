#pragma once

#include "random.h"
#include <armadillo>
#include <functional>
#include <iomanip>
#include <filesystem>
#include <iostream>
#include <cmath>

using namespace std;
using namespace arma;

class Metropolis {
    
    protected:
        
        int _nsteps, _dim;
        double _delta;
        double _a_start, _b_start; 
        string _which, _distr;
        double _scale;
        bool _sim;
        int _accepted = 0, _counts = 0;  
        double _acceptance = 0.0, _alpha = 0.0, _iter = 0; 
        vec _position; 
        arma::field<arma::vec> _pos;
        Random& _rnd;
        int _start_distr, _T; 
    
    public:

        Metropolis(Random& rnd) : _rnd(rnd) {}

        virtual double prob_target(vec pos) = 0;

        virtual void initialize() {
            ifstream input("INPUT/input.dat");
            string data;
             
            while( !input.eof()) {
                input >> data;
                if(data == "DIM") input >> _dim;
                else if(data == "DELTA") input >> _delta;
                else if(data == "STEPS") input >> _nsteps;
                else if(data == "PTRANS") input >> _T;
                else if(data == "PSTART") input >> _start_distr >> _a_start >> _b_start; 
                else if(data == "SYSTEM") input  >> _which >> _scale;
                else if(data == "SIM") input >> _sim;
                else if(data == "ENDINPUT") break;
             }
             cout << "dim: " << _dim << endl;
             cout << "delta: " << _delta << endl;
             cout << "steps: " << _nsteps << endl;
             cout << "ptrans: " << _T << endl;
             cout << "pstart: " << _start_distr << endl;
             cout << "orbital: " << _which << endl;
             cout << "sim: " << _sim << endl;

             input.close();
            if(_sim == 0) empty_file("delta_50_percent");
            _pos.set_size(_nsteps);
            for(int i = 0; i < _nsteps; i++) {
                _pos(i).set_size(_dim);
            }
            if(_T == 1 ) _distr = "gauss";
            else _distr = "uniform";
            cout << "-> SYSTEM INITIALIZED" << endl;
            initialize_position();
            cout << "-> POSITION INITIALIZED" << endl;
        }

        void initialize_position() {
            if(_dim <= 0) throw std::logic_error("Metropolis::initialize_position() - _dim must be > 0");
            _position.set_size(_dim);

            if(_a_start >  _scale && _b_start == 0) {
                _b_start = _a_start;
                for(int i = 0; i < _position.n_elem; i++) {
                _position(i) = _rnd.Rannyu(-_a_start, _b_start);
                }
            }
            for(int i = 0; i < _position.n_elem; i++) {
                if(_start_distr == 0) _position(i) = _rnd.Rannyu(_a_start, _b_start);
                if(_start_distr == 1) _position(i) = _rnd.Gauss(_a_start, _b_start);
                if(_start_distr == 2) _position(i) = _rnd.Exponential(_a_start, _b_start);
                if(_start_distr == 3) _position(i) = _rnd.Cauchy(_a_start, _b_start); 
            }
            if (_scale == 0){
                for(int i = 0; i < _position.n_elem; i++){
                    _position(i) = 1000000;
                }
            }
        }
        
        void step(){
            _counts++;
            cout << "step: " << _counts << endl;
            vec next_position = _position;
            for(int i = 0; i < next_position.n_elem; i++) {
                if(_T == 0) next_position(i) += _rnd.Rannyu(-_delta, _delta);
                if(_T == 1) next_position(i) += _rnd.Gauss(0, _delta);
                if(_T == 2) next_position(i) += _rnd.Exponential(0, _delta);
                if(_T == 3) next_position(i) += _rnd.Cauchy(0, _delta);
            }
            cout << "Next position setted" << endl;
            double p_old = prob_target(_position);
            double p_new = prob_target(next_position);
            _alpha = p_new / p_old;
            cout << "trying acceptance" << endl;
            if(_rnd.Rannyu() < _alpha) {
                _position = next_position;
                _accepted++;
                cout << "accepted" << endl;
            }

            if(_sim == 0 && _counts%100 == 0){
                acceptance_50percent();
                _counts = 0;
                _accepted = 0;
            }
            else if (_sim == 1) {
                if(_counts <= _nsteps) _pos(_counts - 1) = _position;
            }
            cout << "step: " << _counts << " done" << endl;
        }

        void acceptance_50percent() {
            double target = 0.5;
            double tol = 0.005;
            int max_iter = 50;

            _acceptance = (double)_accepted / _counts;

            if(fabs(_acceptance - target) > tol && _iter < max_iter) {
                _delta *= (_acceptance < target) ? 0.95 : 1.05;
                _iter++;
            }
            ofstream out("RESULTS/delta_50_percent_"+ _which +"_" + _distr +".dat", ios::app);
            out << setw(12) << _acceptance << "            " << setw(12) << _delta << endl;
            out.close();
        }

        void print_data(){
            if (_sim == 1){
                cout << "printing data on file" << endl;
                ofstream out;
                out.open("RESULTS/istantaneous_"+ _which + "_" + _distr + ".dat");
                for(int i = 0; i < _nsteps ; i++){
                    for(int j = 0; j < _dim; j++){
                        out << setw(20) << _pos(i)(j);
                    }
                    out << endl;
                }
                out.close();
            }
        }

        void empty_file(string namefile){
            ofstream of1("RESULTS/" + namefile +".dat", ios::trunc);
            if(of1.is_open()) of1.close();
        }

        int get_nstep(){
            return _nsteps;
        }
};

class HidrogenOrbitals : public Metropolis {

    protected:

        string _orbital; 

    public:

        HidrogenOrbitals(Random& rnd) : Metropolis(rnd) {}

        virtual void initialize() override {
            Metropolis::initialize();
            _orbital = _which;
        }

        vec to_spherycal(vec pos) {
            vec pos_sph(3, fill::zeros);
            double r = norm(pos);
            pos_sph(0) = r;
            if (r < 1e-12) { 
                pos_sph(1) = 0;
                pos_sph(2) = 0;
                return pos_sph;
            }
            pos_sph(1) = acos(pos(2)/r);
            pos_sph(2) = atan2(pos(1), pos(0));
            return pos_sph;
        }          

        virtual double prob_target(vec pos) override {
            double r = norm(pos);
            
            if(_orbital == "100") {
                return exp(-2.0 * r); 
            }

            if(_orbital == "210") {
                double z = pos(2);
                return z * z * exp(-r); 
            }
            return 0;
        }
};