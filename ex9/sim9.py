import subprocess
import os
import shutil
import math
import numpy as np
import matplotlib.pyplot as plt

base_dir = "/home/andrea231202/magistrale/numerica/exercises/ex9"
result_dir = os.path.join(base_dir, "RESULTS")
generation_dir = os.path.join(result_dir, "GENERATIONS")


def graph_map():
    
    data = np.loadtxt(os.path.join(result_dir, "map.dat"))

    labels = data[:, 0].astype(int)
    x = data[:, 1]
    y = data[:, 2]
    
    plt.figure(figsize=(15, 10))
    plt.scatter(x, y, color='red', s=30)

    for i in range(len(labels)):
        plt.text(x[i], y[i], str(labels[i]), 
                 fontsize=12, 
                 verticalalignment='bottom', 
                 horizontalalignment='left')

    plt.grid(True, linestyle='--', alpha=0.5)
    plt.xlabel("x")
    plt.ylabel("y")
    plt.title("country map")
    
    plt.show()



def ave_best_path_gen(i):
    
    data = np.loadtxt(os.path.join(generation_dir, f"generation_{i}.dat"), usecols=1)
    individuals = len(data)
    
    half = individuals // 2
    lengths = data[:half]
    average_gen = np.mean(lengths)
    
    return average_gen



def ave_best_path():
    
    with open("INPUT/input.dat", "r") as file:
        for line in file:
            if line.startswith("STEPS"):
                steps = int(line.split()[1])
                break
    
    averages = np.zeros(steps + 1);
    averages[0] = ave_best_path_gen(-1)
    
    for i in range(steps):
        averages[i + 1] = ave_best_path_gen(i)
    
    return averages;



def best_path_behaviour():
    
    ave_best = ave_best_path()
    x = np.arange(len(ave_best))
    
    plt.figure(figsize=(15, 10))
    plt.plot(x, ave_best, c='red', ls='-', lw=1)
    plt.grid(True, linestyle='--', alpha=0.5)
    plt.xlabel("step")
    plt.ylabel("L_best")
    plt.title("Best-Path Length")
    plt.show()



def read_input(input):

    with open("INPUT/input.dat", "r") as file:
        for line in file:
            if line.startswith(input):
                quantity = int(line.split()[1])
                break
    return quantity



def plot_best_path_gen(gen):
    with open(os.path.join(generation_dir, f"generation_{gen}.dat"), "r") as f:
        first_line = f.readline().strip()

    parts = first_line.replace(":", "").split()
    zero_index = parts.index("0")
    path = list(map(int, parts[zero_index + 2:]))
    path.append(path[0]) 

    map_data = np.loadtxt(os.path.join(result_dir, "map.dat"))
    x_path = []
    y_path = []

    for city_index in path:
        row = map_data[map_data[:, 0] == city_index][0]
        x_path.append(row[1])
        y_path.append(row[2])

    plt.figure(figsize=(10, 10))
    plt.plot(x_path, y_path, c='red', ls='--', lw=2, zorder=1)
    plt.scatter(x_path, y_path, c='blue', s=40, zorder=2)

    for i in range(len(path)-1):
        plt.text(x_path[i], y_path[i], f" {path[i]}", 
                 fontsize=10, 
                 verticalalignment='bottom')

    plt.grid(True, linestyle='--', alpha=0.5)
    plt.xlabel("x")
    plt.ylabel("y")
    plt.title(f"Best Path - Generation {gen}")
    plt.show()