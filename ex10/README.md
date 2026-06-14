# NUMERICAL EXERCISE 10

## PROGRAM DESCRIPTION
The program computes the best path between all the Italian main cities using parallel tempering

## MAIN SOURCE FILES
main.cpp, individual.h, population.h, metropolis.h,  random.cpp, random.h


## COMPILATION AND EXECUTION
The program is compiled by Makefile, here the command to launch for compilation and execution on terminal in the current directory:

### - COMPILATION
make

### - EXECUTION
mpirun -np N ./main.exe
(N number of cores)


## INPUT
Input files are found in directry INPUT which contains file with the coordinate of all the cities.

## OUTPUT
In directory RESULTS one can found the results of the simulations.

## NOTEBOOK
Now by using tools of file sim10.py one can visualize results of simulations on the notebook LSN_Exercise_10.ipynb. 