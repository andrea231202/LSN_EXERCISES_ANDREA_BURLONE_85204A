# NUMERICAL EXERCISE 09

## PROGRAM DESCRIPTION
The program computes the best path between 34 cities in different shape by using genetic algorithm.

## MAIN SOURCE FILES
main.cpp, individual.h, population.h, random.cpp, random.h


## COMPILATION AND EXECUTION
The program is compiled by Makefile, here the command to launch for compilation and execution on terminal in the current directory:

### - COMPILATION
make

### - EXECUTION
./main.exe


## INPUT
Input files are found in directory INPUT In these one found: input.dat:

- EXAMPLE OF input.metro:
CITIES 34
SHAPE 0
DIMENSION 5000
INDIVIDUALS 16
EXPONENT 3.0
PROBABILITY_MUTATION 0.03 0.07 0.03 0.05
PROBABILITY_CROSS 0.8
STARTING 0
STEPS 100000
ENDINPUT

## OUTPUT
In directory RESULTS one can found the results of the simulations.

## NOTEBOOK
Now by using tools of file sim9.py one can visualize results of simulations on the notebook LSN_Exercise_09.ipynb. 