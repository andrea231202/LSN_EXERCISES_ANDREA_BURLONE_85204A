#include <iostream>
#include <fstream>
#include <string>
#include <vector>
#include <numbers>
#include <cmath>
#include <iomanip>
#include "gplot++.h"
#include "random.h"

using namespace std;


vector<double> ave2(vector<double> );                                                        // square mean
double error(vector<double>, vector<double>, int);                                           // errors computation
vector<double> sum_prog(vector<double>);                                                     // progressive average for datablocking
vector<double> sigmas(vector<double>, vector<double>);                                       // progressive sigmas
double r_square(vector<double>);                                                             // computation of the square of distance
double Pi_Buffon(Random&, int, double, double);                                              // Pi to be evaluated by buffon simulation like exercise 1.3
void vector_graph_RW(vector<double>&, vector<double>&, vector<vector<double>>,  int);
 
int main (int argc, char *argv[]){

   Random rnd;
   rnd.Initialize();

   int N = 10000;
   int M = 100;
   double a = 1;
   int l = 50;
   double Pi = Pi_Buffon(rnd, 100000, 9, 3);
   vector<double>pos(3);
   vector<double>pos_cont(3);
   
   for(int i = 0 ; i < N; i++) {
      int axis = (int)rnd.Rannyu(0,3);
      double vers = rnd.Rannyu(-1,1);
      double costheta = rnd.Rannyu(-1, 1);
      double sintheta = sqrt(1 - costheta*costheta);
      double phi = rnd.Rannyu()*2*Pi;
      pos_cont[0] += sintheta*cos(phi);
      pos_cont[1] += sintheta*sin(phi);
      pos_cont[2] += costheta;
      if(axis == 3) {
         axis = 2;
      }
      if(vers > 0) pos[axis] += a;
      else pos[axis] -= a;
   }

   int n_passi = 100;
   vector<vector<double>> ave_rw(n_passi + 1, vector<double>(M, 0));
   vector<vector<double>> ave_rw_cont(n_passi + 1, vector<double>(M, 0));
   double dim = N/M;

   int block = 0;
   // ---- file containing coordinates of time evolution of the process
   ofstream out_traj_disc("../RESULTS/trajectory_discrete.dat");
   ofstream out_traj_cont("../RESULTS/trajectory_continuum.dat");

   for(int i = 0; i < M; i++) { 
      for(int j = 0; j < dim; j++) {
         fill(pos.begin(), pos.end(), 0.0);
         fill(pos_cont.begin(), pos_cont.end(), 0.0);

         if(i == block && j == block) {
            out_traj_disc << pos[0] << " " << pos[1] << " " << pos[2] << endl;
            out_traj_cont << pos_cont[0] << " " << pos_cont[1] << " " << pos_cont[2] << endl;
         }

         ave_rw[0][i] += 0; 
         ave_rw_cont[0][i] += 0;
         for(int k = 1; k <= n_passi; k++) {

            int axis = (int)rnd.Rannyu(0,3);
            double vers = rnd.Rannyu(-1, 1);
            double costheta = rnd.Rannyu(-1, 1);
            double sintheta = sqrt(1 - costheta*costheta);
            double phi = rnd.Rannyu()*2*Pi;

            pos_cont[0] += sintheta*cos(phi);
            pos_cont[1] += sintheta*sin(phi);
            pos_cont[2] += costheta;

            if(axis == 3) axis = 2;
            if(vers > 0) pos[axis] += a;
            else pos[axis] -= a;

            if(i == block && j == block) {
               out_traj_disc << pos[0] << " " << pos[1] << " " << pos[2] << endl;
               out_traj_cont << pos_cont[0] << " " << pos_cont[1] << " " << pos_cont[2] << endl;
            }

            double r2 = r_square(pos);
            double r2_cont = r_square(pos_cont);

            ave_rw[k][i] += r2;
            ave_rw_cont[k][i] += r2_cont;
         }
      }

      for(int k = 0; k <= n_passi; k++) {

         ave_rw[k][i] /= dim;
         ave_rw_cont[k][i] /= dim;

      }
   }

   out_traj_disc.close();
   out_traj_cont.close();
   
   vector<double> r2_end(n_passi + 1);
   vector<double> r2_end_err(n_passi + 1);
   vector<double> r2_end_cont(n_passi + 1);
   vector<double> r2_end_err_cont(n_passi + 1);

   vector_graph_RW(r2_end, r2_end_err, ave_rw, n_passi);
   vector_graph_RW(r2_end_cont, r2_end_err_cont, ave_rw_cont, n_passi);

   // ---- file containing the value or the mean distance in both cases
   ofstream out1("../RESULTS/rw_discrete.dat");
   ofstream out2("../RESULTS/rw_continuum.dat");

   for(int i = 1; i <= n_passi; i++) {

      out1 <<i << " " << r2_end[i] << " " << r2_end_err[i] << endl; 
      out2 <<i << " " << r2_end_cont[i] << " " << r2_end_err_cont[i] << endl; 

   }
   
   out1.close();
   out2.close();

   rnd.SaveSeed();
   return 0;
}


// implementation of functions
vector <double> ave2(vector<double> ave) {
   vector<double> ave2(ave.size());
   for(int i = 0; i < ave.size(); i++) {
      ave2[i] = ave[i]*ave[i];
   }
   return ave2;
}

double error(vector<double> AV1, vector<double> AV2, int n) {
   if (n == 0) {return 0;}
   double variance = AV2[n] - (AV1[n] * AV1[n]);
   if (variance < 0) variance = 0; return sqrt(variance / n); 
}


vector<double> sum_prog(vector<double> ave) {
   vector<double> sum_prog(ave.size());
   for(int i = 0; i < ave.size(); i++) {
      for(int j = 0; j <= i; j++) {
         sum_prog[i] += ave[j];
      }
      sum_prog[i] /= (i + 1);
   }
   return sum_prog;
}


vector<double> sigmas(vector<double> sum_prog, vector<double> sum_prog_square) {
   vector<double> err_prog(sum_prog.size());
   for(int i = 0; i < sum_prog.size(); i++) {
      err_prog[i] = error(sum_prog, sum_prog_square, i);
   }
   return err_prog;
}


void to_plot(vector<double> distr, vector<double> error, string filename, double center) {
   ofstream out("../RESULTS/" + filename + ".dat");
   for(int i = 0; i < distr.size(); i++){
      out << setw(15) << i
          << setw(15) << distr[i] - center
          << setw(15) << error[i] << endl;
   }
   out.close();
}


double r_square(vector<double> pos) {
   double sum = 0;
   for(int i = 0; i < pos.size(); i++) {
      sum += pos[i]*pos[i];
   }
   return sum;
}

double Pi_Buffon(Random& rnd, int N, double d, double L){
   if(L > d) cout << "The model does not supports this relative lenghts" << endl;
   if(d - L > 100) cout << "The model is not valide for these proportions" << endl;
   //double Pi_mc = mc_Pi(rnd, 100000);
   double hit = 0;
   for(int i = 0; i < N; i++) {
      //double theta = rnd.Rannyu()*Pi_mc/2;
      double xm = rnd.Rannyu()*(d/2);
      double y, z, r;
      do {
         y = rnd.Rannyu(-1,1);
         z = rnd.Rannyu(-1,1);
         r = sqrt(y*y +z*z);
      } while(r > 1);
      double sintheta = fabs(y)/r;
      if(xm <= (L/2)*sintheta) hit++;
   }
   double P = (double)hit/(double)N;
   double simulated_Pi = (2*L)/(P*d);
   return simulated_Pi;
}

void vector_graph_RW(vector<double>& r2_end, vector<double>& r2_end_err, vector<vector<double>> ave_rw,  int n_passi) {
   for(int k = 1; k <= n_passi; k++) {
      vector<double> ave = ave_rw[k]; 
      vector<double> ave_square = ave2(ave);
      vector<double> prog = sum_prog(ave);
      vector<double> prog2 = sum_prog(ave_square);
      vector<double> errors = sigmas(prog, prog2);
      double mean = prog.back();
      double sigma = errors.back();
      if(mean > 0) { 
         r2_end[k] = sqrt(mean);
         r2_end_err[k] = sigma / (2.0 * sqrt(mean));
      } else {
         r2_end[k] = 0;
         r2_end_err[k] = 0;
      }
   }
}



