# NUMERICAL EXERCISE 05

## PROGRAM DESCRIPTION
The program computes the progressive behaviours o fthe dimension of quantum hydrogen orbital 100 and 210 and shows the spatial distribution. All done by using mìmetropolis algorithm.

## MAIN SOURCE FILES
main.cpp, metropolis.h


## COMPILATION AND EXECUTION
The program is compiled by Makefile, here the command to launch for compilation and execution on terminal in the current directory:

### - COMPILATION
make

### - EXECUTION
./main.exe  for different case by changing input file.


## INPUT
Input files are found in directory INPUT. In these one found: input.dat.

- EXAMPLE OF input.dat
DIM         3
DELTA       1
STEPS       100000
PTRANS      0
PSTART      0 -1.0 1.0  
SYSTEM      100 0
SIM         0
ENDINPUT


## OUTPUT
In directory RESULTS one can found the results of the simulations.

## NOTEBOOK
Now by using tools of file sim5.py one can visualize results of simulations on the notebook LSN_Exercise_05.ipynb. In this case the computation of progressive average is assigned to the script instead of the c++ sources file wiìhich produces istantaneous measures.