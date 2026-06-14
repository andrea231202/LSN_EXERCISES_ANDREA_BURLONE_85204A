import subprocess
import os
import shutil
import math
import numpy as np
import matplotlib.pyplot as plt

base_dir = "/home/andrea231202/magistrale/numerica/exercises/ex10"
result_dir = os.path.join(base_dir, "RESULTS")


def graph_map():
    
    data = np.loadtxt(os.path.join(result_dir, "map.dat"))

    labels = data[:, 0].astype(int)
    x = data[:, 1]
    y = data[:, 2]
    
    plt.figure(figsize=(13, 10))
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


def plot_best_path():
    try:
        ordered_coor = np.loadtxt("RESULTS/best_path.dat")
    except IOError:
        print("Errore: Manca il file!")
        return
    x_path = ordered_coor[:, 1]
    y_path = ordered_coor[:, 2]
    index_path = ordered_coor[:, 0]
    x_path = np.append(x_path, x_path[0])
    y_path = np.append(y_path, y_path[0])
    index_path = np.append(index_path, index_path[0])
    plt.figure(figsize=(13, 10))
    plt.plot(x_path, y_path, '-', color='blue', linewidth=1.5, label='Percorso PT')
    plt.scatter(x_path, y_path, color='red', s=25, zorder=3, label='Province')
    plt.scatter(x_path[0], y_path[0], color='green', s=100, marker='*', zorder=4, label='Starting city (0)')
    for i in range(len(ordered_coor)):
        plt.text(x_path[i], y_path[i], str(int(index_path[i])), fontsize=8, ha='left', va='bottom')
    plt.xlabel("X")
    plt.ylabel("Y")
    plt.title("Miglior Percorso TSP Ottimizzato")
    plt.axis('equal')
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.legend()
    plt.show()



def path_behaviour():
    data = np.loadtxt("RESULTS/path_behaviour.dat")
    x = np.arange(len(data))
    plt.figure(figsize=(13, 10))
    plt.plot(x, data, '-', color='blue', linewidth=1.5, label='Path behaviour')
    plt.xlabel("trials")
    plt.ylabel("length")
    plt.title("Best_Path")
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.legend()
    plt.show()