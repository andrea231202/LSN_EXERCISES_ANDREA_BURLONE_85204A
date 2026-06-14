# NUMERICAL EXERCISE 04

## PROGRAM DESCRIPTION
The program computes the progressive behaviours of  some thermodynamic quantities of a gas system which is simulated to evolve by MD using Verlet algorithm.


## MAIN SOURCE FILES
The source files are in the directory: NSL_SIMULATOR/SOURCE.
Here one can found: NSL_SIMULATOR.cpp, particle.cpp, particle.h, system.cpp, system.h, random. cpp, random.h.


## COMPILATION AND EXECUTION
The program is compiled by Makefile, here the command to launch for compilation and execution on terminal in directory NSL_SIMULATOR/SOURCE. 

### - COMPILATION
make

### - EXECUTION
After compiling on terminal, one can run the simulations requested by the exercise directly on Jupyter notebook LSN_Exerrcise_04.ipynb. These is possible using tools for running all the simulations implemented in file script sim4.py.


## INPUT
Input files are found in directory NSL_SIMULATOR/INPUT. In these one found: input.dat, properties.dat and different file of initial configurations.

- EXAMPLE OF input.dat
SIMULATION_TYPE 0
RESTART 1
TEMP 2.00
NPART 108
RHO 0.05
R_CUT 5.0
DELTA 0.002
NBLOCKS 100
NSTEPS 10
ENDINPUT

- EXAMPLE OF property.dat
POTENTIAL_ENERGY        
KINETIC_ENERGY          
TOTAL_ENERGY
TEMPERATURE             
PRESSURE                
GOFR               100
POFV               30
ENDPROPERTIES

## OUTPUT
In directory RESULTS one can found the results of the simulation moved by the file sim4.py from the directory of the simulator NSL_SIMULATOR/OUTPUT


## NOTEBOOK
Here all the simulation are automatized in the notebookk LSN_Exercise_04.ipynb