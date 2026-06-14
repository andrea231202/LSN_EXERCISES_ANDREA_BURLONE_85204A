# NUMERICAL EXERCISE 07

## PROGRAM DESCRIPTION
The program computes the progressive behaviour of the mean dimension of a gas system and analyzes the autocorrelaations in istantaneous measure of the potential energy of the system, finlly wants to reptoduce the radial distribution. All by comparing MC and MD algorithma.

## MAIN SOURCE FILES
The source files are in the directory: NSL_SIMULATOR/SOURCE.
Here one can found: NSL_SIMULATOR.cpp, particle.cpp, particle.h, system.cpp, system.h, random. cpp, random.h.


## COMPILATION AND EXECUTION
The program is compiled by Makefile, here the command to launch for compilation and execution on terminal in directory NSL_SIMULATOR/SOURCE. 

### - COMPILATION
make

### - EXECUTION
After compiling on terminal, one can run the simulations requested by the exercise directly on Jupyter notebook LSN_Exerrcise_07.ipynb. These is possible using tools for running all the simulations implemented in file script sim7.py.


## INPUT
Input files are found in directory NSL_SIMULATOR/INPUT. In these one found: input.dat, properties.dat and different file of initial configurations.

- EXAMPLE OF input.dat
SIMULATION_TYPE 0
RESTART 0
TEMP 1.90
NPART 108
RHO 0.8
R_CUT 2.5
DELTA 0.001
NBLOCKS 105
NSTEPS 1000
ENDINPUT



- EXAMPLE OF property.dat
TOTAL_ENERGY
POTENTIAL_ENERGY
KINETIC_ENERGY
POTENTIAL_ENERGY
TEMPERATURE
PRESSURE
GOFR    75

ENDPROPERTIES


## OUTPUT
In directory RESULTS one can found the results of the simulation moved by the file sim5.py from the directory of the simulator NSL_SIMULATOR/OUTPUT


## NOTEBOOK
Here all the simulation  are automatized in the notebookk LSN_Exercise_07.ipynb