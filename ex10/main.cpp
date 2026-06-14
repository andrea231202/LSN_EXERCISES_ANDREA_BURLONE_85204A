#include "mpi.h"
#include<iostream>
#include<fstream>
#include<armadillo>
#include "random.h"
#include "individual.h"
#include "metropolis.h"

using namespace std;
using namespace arma;

int main(int argc, char* argv[]){
    
    // -- initialization of parallel computation
    MPI_Init(&argc, &argv);
    int size, rank;
    MPI_Comm_size(MPI_COMM_WORLD, &size); 
    MPI_Comm_rank(MPI_COMM_WORLD, &rank);
    // -- initialization of different seed for each core
    Random rnd;
    rnd.initialize(rank);
    // -- introduction of metropolis object
    Metropolis metro(rnd);
    metro.initialize();
        // -- simulation parameters
    double T_min = metro.get_t_min();
    double T_max = metro.get_t_max();
    double T_core = T_min * pow(T_max / T_min, (double)rank / (size - 1));
    double my_beta = 1.0 / T_core;
    metro.set_temperature(T_core);
    int _n_cities = metro.get_ncities();

    if(rank == 0) cout << "Simulation PT started with " << size << " cores." << endl;

    int attempts = 0;
    int accepted = 0;
    int trials = metro.get_trials();

    ofstream output("RESULTS/path_behaviour.dat");
    // -- parallel loop
    for(int i = 0; i < trials ; i++) {
        // -- local loop
        for(int j = 0; j < metro.get_steps(); j++) {
            metro.step();
        }
        
        // -- exchange phase
        double L_core = metro.get_path().path_length();
        MPI_Barrier(MPI_COMM_WORLD);
        
        // -- couples 
        for(int p = 0; p < 2; p++){
            int partn = -1;
            if((rank % 2) == p) partn = rank + 1;
            else partn = rank - 1;
            
            if(partn >= 0 && partn < size){
                attempts++;
                double L_partn, beta_partn;
                
                // -- exchange of L and computation of beta partn
                beta_partn = 1.0 / (T_min * pow(T_max / T_min, (double)partn / (size - 1)));
                MPI_Sendrecv(&L_core, 1, MPI_DOUBLE, partn, 0,
                             &L_partn, 1, MPI_DOUBLE, partn, 0,
                             MPI_COMM_WORLD, MPI_STATUS_IGNORE);
                             
                // -- sincronization of decision for excaìhange
                int local_exchange = 0;
                if(rank < partn){
                    double prob = exp((my_beta - beta_partn) * (L_core - L_partn));
                    if (rnd.Rannyu() < prob) local_exchange = 1;
                }
                
                // -- exchang of decision between the two partners
                int partner_exchange = 0;
                MPI_Sendrecv(&local_exchange, 1, MPI_INT, partn, 2,
                             &partner_exchange, 1, MPI_INT, partn, 2,
                             MPI_COMM_WORLD, MPI_STATUS_IGNORE);
                
                // -- the exchange is done if minor-t partner decides to exchange
                bool do_exchange = false;
                if(rank < partn) do_exchange = (local_exchange == 1);
                else do_exchange = (partner_exchange == 1);
                
                if (do_exchange) {
                    accepted++;
                    ivec my_vec = metro.get_path().get_individual();
                    ivec partner_vec(_n_cities);
                    
                    // -- exchange of vectors
                    MPI_Sendrecv(my_vec.memptr(), _n_cities, MPI_LONG_LONG_INT, partn, 1,
                                 partner_vec.memptr(), _n_cities, MPI_LONG_LONG_INT, partn, 1,
                                 MPI_COMM_WORLD, MPI_STATUS_IGNORE);
                    
                    metro.set_path(partner_vec);
                    L_core = metro.get_path().path_length();
                }
            }
        }
        
        // -- printing of best path for each trials
        if(rank == 0)   output << L_core << endl;
        if (i % 50 == 0 && rank == 0) {
            cout << "Stadio " << i << " | L_best (T=" << T_core << "): " << L_core << endl;
        }
    }
    output.close();
    
    if (rank == 0) {
        cout << "uploading of best path..." << endl;
        Individual best_path = metro.get_path();
        ivec indexes = best_path.get_individual();
        arma::field<City> cities_map = best_path.get_cities();
        ofstream out_path("RESULTS/best_path.dat");
        for(int i = 0; i < indexes.n_elem; i++) {
            int city_idx = indexes(i);
            out_path << cities_map(city_idx).__index << " " << cities_map(city_idx).__x << " " 
                 << cities_map(city_idx).__y << endl;
        }
        out_path.close();
    }
    
    MPI_Finalize();
    return 0;
}