# NUMERICAL EXERCISE 01

## PROGRAM DESCRIPTION
1.1 The program computes, by using data blocking method average, variance and cumulative distribution extracting data from a uniform distribution

1.2 The program proves the CLT by increasing the number of indipendent extraction from different sample districutions

1.3 The program simulates Buffon's experiment


## MAIN SOURCE FILES
1.1 main.cpp, average.h, datablock.h, random.cpp, random.h (classes)
1.2 main.cpp, random.cpp, random.h (functions)
1.3 main.cpp, buffon.h, random.cpp, random.h (functions)
All programs are compiled by Makefile.


## COMPILATION AND EXECUTION
In the current directory there are three subdirectory (1.1, 1.2, 1.3) related to each point of exercise, the command shown below have to be launch on terminal after moving in these directory, by the command cd.

### - COMPILATION
make

### - EXECUTION
./main.exe


## INPUT 
These programs does not require input file a part for the classes random.h which takes seed.in for generate pseudo random variables

## OUTPUT
In directory RESULTS one can found the results of each point of the exercise

## NOTEBOOK
After running all experiments, by uploading python script in Notebook LSN_Exercise_01.ipynb, one can visualize results by running the relative cell.