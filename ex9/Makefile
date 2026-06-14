CC = g++
CFLAGS = -Wall -O3 --std=c++17
AFLAGS = -larmadillo

main.exe: main.o random.o
	$(CC) main.o random.o -o main.exe $(AFLAGS)

main.o: main.cpp population.h individual.h random.h
	$(CC) -c main.cpp -o main.o $(CFLAGS)

random.o: random.cpp random.h
	$(CC) -c random.cpp -o random.o $(CFLAGS)

clean:
	rm -f *.o main.exe seed.out