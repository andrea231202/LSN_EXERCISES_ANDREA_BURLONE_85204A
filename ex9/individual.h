#pragma once

#include <iostream>
#include <cmath>
#include <armadillo>
#include <fstream>
#include <iomanip>
#include <numbers>
#include "random.h"


using namespace std;
using namespace arma;


// City struct ------------------------------------------------
struct City {
    int __index;
    double __x, __y;
};


// individual class ------------------------------------------------
class Individual {

    protected:
        ivec _individual;                               // vector of integers , rapresents a single path
        Random* _rnd;                                   
        double _path_length;

        arma::field<City> _cities;
        int _n_cities;
        int _shape;
        double _r;

        int _starter;
        
    
    public:
        Individual() : _rnd(0) {}                       // null constructor
        Individual(Random* rnd) : _rnd(rnd) {}          // constructor with * 
        // ---- to set countries
        void set_map();                                 // creates the map of the country
        void set_map_from(const Individual& other);     // copies map created from first individual of population in all others
        // ---- getters and setters for map and cities
        arma::field<City> get_cities();                       // returns struct City
        void set_ncities(int number);                   // modifies number of cities of map
        void set_shape(int shape);                      // modifies shape of land
        int get_ncities();  
        void set_r(double r);                            // returns the number of cities of country
        // ---- tool to compute vost function
        City to_coordinate(int index);                  // codes the number of the city with specific coordinates
        double norm_ij(int i, int j);                   // calculates the distance between two cities
        void path_length();                             // calculates the length of the path of an individual
        double get_length();                            // returns length of a path of a single individual
        // ---- initialization of individual
        void set_individual(int index);                 // initialize a single individual with fixed index cities
        bool checker_individual();                      // controls if inidivdual can exists
        int get_component(int i);                       // returns component i of individual
        void set_component(int i, int j);               // modifies i component of individual
        int get_size();                                 // returns the number of cities of individual
        void set_starter(int start);                    // modifies initial city of paths
        ivec get_individual();
        void set_individual(ivec ind);
        bool check();                                   // check of a single individual if all index are different and if starter is right
        // ---- individual operator
        Individual& operator=(const Individual& other); // operator of assignement for individuals
        bool operator==(const Individual& other) const; // comparison operator between two individuals
        // --- mutation of a single individual
        void pair_permutation();
        void shift_n();
        void m_permutation();
        void m_inversion();

    

};


// 1. FUNCTION TO INIIALIZE SYSTEM OF POPULATION CLASS
void Individual :: set_map(){
    _cities.set_size(_n_cities);
    double min_dist = 0.01;
    for(int i = 0; i < _n_cities; i++){
        bool overlap;
        double new_x, new_y;
        do {
            overlap = false;
            if (_shape == 0){
                double theta = _rnd->Rannyu(0, 2*M_PI);
                new_x = _r * cos(theta);
                new_y = _r * sin(theta);
            }
            if (_shape == 1) {
                new_x = _rnd->Rannyu(-_r, _r);
                new_y = _rnd->Rannyu(-_r, _r);
                if(new_x == -_r) new_x += 1e-9;
                if(new_y == -_r) new_y += 1e-9;
            }
            for(int j = 0; j < i; j++){
                double dist = sqrt(pow(new_x - _cities(j).__x, 2) + pow(new_y - _cities(j).__y, 2));
                if(dist < min_dist){
                    overlap = true;
                    break;
                }
            }
        } while(overlap);
        _cities(i).__index = i;
        _cities(i).__x = new_x;
        _cities(i).__y = new_y;
    }
}

void Individual::set_map_from(const Individual& other) {
    _cities = other._cities;
    _n_cities = other._n_cities;
    _shape = other._shape;
    _r = other._r;
    _starter = other._starter;
}

arma::field<City> Individual :: get_cities(){
    return _cities;
}

int Individual :: get_ncities(){
    return _n_cities;
}

void Individual :: set_ncities(int number){
    _n_cities = number;
}

void Individual :: set_shape(int shape){
    _shape = shape;
}

void Individual :: set_r(double r){
    _r = r;
}


// 2. FUNCTION FOR COMPUTING LENGTH OF PATH OF SINGLE INDIVIDUAL
City Individual:: to_coordinate(int index){
    return _cities(index);
}

double Individual:: norm_ij(int i, int j){
    City city1;
    City city2;
    city1 = to_coordinate(i);
    city2 = to_coordinate(j);
    double x = city1.__x - city2.__x;
    double y = city1.__y - city2.__y;
    return sqrt( x*x + y*y );
}

void Individual:: path_length(){
    double length = 0;
    for(int i = 0; i < _individual.size(); i++){
        if(i == _individual.size() - 1) length += norm_ij(_individual(i), _individual(0));
        else length += norm_ij(_individual(i), _individual(i+1));
    }
    _path_length = length;
    
}

double Individual :: get_length(){
    return _path_length;
}


// 3. FUNCTION TO INITIALIZE INDIVIDUAL
void Individual::set_individual(int index){
    _starter = index;
    _individual.set_size(_n_cities);
    ivec temp(_n_cities - 1);
    int k = 0;
    for(int i = 0; i < _n_cities; i++){
        if(i != index){
            temp(k++) = i;
        }
    }
    for(int i = temp.n_elem - 1; i > 0; i--){
        int j = (int)_rnd->Rannyu(0, i + 1);
        int swap = temp(i);
        temp(i) = temp(j);
        temp(j) = swap;
    }
    _individual(0) = index;
    for(int i = 0; i < temp.n_elem; i++){
        _individual(i + 1) = temp(i);
    }
}

int Individual :: get_component(int i) {
    return _individual(i);
}

void Individual :: set_component(int i, int j){
    _individual(i) = j;
}

int Individual :: get_size(){
    return _individual.size();
}

void Individual :: set_starter(int start)  {
    _starter = start;
}

ivec Individual :: get_individual(){
    return _individual;
}

void Individual :: set_individual(ivec ind){
    _individual = ind;
}

bool Individual::check() {
    if (_individual.n_elem != _n_cities) return false;
    if ((int)_individual(0) != _starter) return false;

    ivec unique_cities = arma::unique(_individual);
    
    if (unique_cities.n_elem != _n_cities) return false;

    return true;
}

// 4. OPERATOR OF INIDIVDUAL ASSIGNEMENT, AND COMPARISON
Individual& Individual::operator=(const Individual& other) {
    if (this == &other) return *this;
    set_map_from(other);
    _individual = other._individual;
    _path_length = other._path_length;
    _rnd = other._rnd;  
    

    return *this;
}

bool Individual::operator==(const Individual& other) const {
    if (_individual.size() != other._individual.size()) return false;
    
    for (int i = 0; i < _individual.size(); i++) {
        if (_individual(i) != other._individual(i)) return false;
    }
    
    return true;
}


// 5. GENETIC MUTATIONS FOR SINGLE INDIVIDUAL
void Individual::pair_permutation() {
    int i = (int)_rnd->Rannyu(1, _n_cities);
    int j = (int)_rnd->Rannyu(1, _n_cities);

    if(i == j) {
        do j = (int)_rnd->Rannyu(1, _n_cities);
        while(i == j);
    }

    _individual.swap_rows(i, j);
}

void Individual::shift_n() {
    int n_mob = _n_cities - 1; 
    int n = (int)_rnd->Rannyu(1, n_mob); 
    
    ivec body = _individual.subvec(1, _n_cities - 1);
    body = arma::shift(body, n);
    _individual.subvec(1, _n_cities - 1) = body;
}

void Individual::m_permutation() {
    int n_half = (_n_cities - 1) / 2;
    int m = (int)_rnd->Rannyu(1, n_half + 1); 
    
    int start1 = (int)_rnd->Rannyu(1, n_half - m + 2);
    int start2 = (int)_rnd->Rannyu(n_half + 1, _n_cities - m + 1);

    ivec block1 = _individual.subvec(start1, start1 + m - 1);
    _individual.subvec(start1, start1 + m - 1) = _individual.subvec(start2, start2 + m - 1);
    _individual.subvec(start2, start2 + m - 1) = block1;
}

void Individual::m_inversion() {
    int m = (int)_rnd->Rannyu(2, _n_cities);
    int start = (int)_rnd->Rannyu(1, _n_cities - m + 1);

    _individual.subvec(start, start + m - 1) = arma::reverse(_individual.subvec(start, start + m - 1));
}







