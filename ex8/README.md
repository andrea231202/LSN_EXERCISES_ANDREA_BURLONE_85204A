# NUMERICAL EXERCISE 08

## PROGRAM DESCRIPTION
The program computes the wavefunction distribution of the ground state of quantum system using algorithm of Metropolis to sample the distribution and Simulated Annealing to minimize the parameters.

## MAIN SOURCE FILES
main.cpp, metropolis.h, datablock.h


## COMPILATION AND EXECUTION
The program is compiled by Makefile, here the command to launch for compilation and execution on terminal in the current directory:

### - COMPILATION
make

### - EXECUTION
./main.exe


## INPUT
Input files are found in directory INPUT In these one found: input.metro input.sa:

- EXAMPLE OF input.metro:
DIM 1
DELTA 1.0
STEPS 20000
BLOCKS 100
STEPS_EQ 10000
START_POS 0.0
FLAG_SA 1
ENDINPUT

EXAMPLE OF input.sa:
PARAMS  0.1 0.1
TEMP 5.0 
COOL 0.95
DELTA_SA 0.05
STEPS_SA 50
ENDINPUT

## OUTPUT
In directory RESULTS one can found the results of the simulations.

## NOTEBOOK
Now by using tools of file sim8.py one can visualize results of simulations on the notebook LSN_Exercise_08.ipynb. 