# NUMERICAL EXERCISE 06

## PROGRAM DESCRIPTION
The program computes the progressive behaviours of  some thermodynamic quantities of a 1D ising Model which is simulated to evolve by using Metropolis and Gibbs algorithms compared. In particular it computes the behaviour of some quantity as a funciton of temperature in various cases.


## MAIN SOURCE FILES
The source files are in the directory: NSL_SIMULATOR/SOURCE.
Here one can found: NSL_SIMULATOR.cpp, particle.cpp, particle.h, system.cpp, system.h, random. cpp, random.h.


## COMPILATION AND EXECUTION
The program is compiled by Makefile, here the command to launch for compilation and execution on terminal in directory NSL_SIMULATOR/SOURCE. 

### - COMPILATION
make

### - EXECUTION
After compiling on terminal, one can run the simulations requested by the exercise directly on Jupyter notebook LSN_Exerrcise_06.ipynb. These is possible using tools for running all the simulations implemented in file script sim6.py.


## INPUT
Input files are found in directory NSL_SIMULATOR/INPUT. In these one found: input.dat, properties.dat and different file of initial configurations.

- EXAMPLE OF input.dat
SIMULATION_TYPE 3 1.00 0.02
RESTART 1
TEMP 0.50
NPART 50
RHO 1.0
R_CUT 0.0
DELTA 0.1
NBLOCKS 1000
NSTEPS 1000
ENDINPUT


- EXAMPLE OF property.dat
TOTAL_ENERGY
MAGNETIZATION
SPECIFIC_HEAT
SUSCEPTIBILITY
ENDPROPERTIES


## OUTPUT
In directory RESULTS one can found the results of the simulation moved by the file sim5.py from the directory of the simulator NSL_SIMULATOR/OUTPUT


## NOTEBOOK
Here all the simulationS are automatized in the notebookk LSN_Exercise_06.ipynb