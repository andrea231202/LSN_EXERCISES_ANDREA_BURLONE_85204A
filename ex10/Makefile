CC = mpicxx -cxx=g++
CFLAGS = -Wall -O3 --std=c++17

IFLAGS = -I/usr/include -I/usr/local/include -I$(CONDA_PREFIX)/include
LFLAGS = -L/usr/lib -L/usr/local/lib -L$(CONDA_PREFIX)/lib
AFLAGS = -larmadillo

main.exe: main.o random.o
	$(CC) main.o random.o -o main.exe $(LFLAGS) $(AFLAGS)

main.o: main.cpp individual.h metropolis.h random.h
	$(CC) -c main.cpp -o main.o $(CFLAGS) $(IFLAGS)

random.o: random.cpp random.h
	$(CC) -c random.cpp -o random.o $(CFLAGS) $(IFLAGS)

clean:
	rm -f *.o main.exe seed.out