import os
import numpy as np
import matplotlib.pyplot as plt

base_dir = "/home/andrea231202/magistrale/numerica/exercises/ex1"
result_dir = os.path.join(base_dir, "RESULTS")

def graph_data_blocking(filename, flag, true_value):
    data = np.loadtxt(os.path.join(result_dir, f"{filename}.dat"))
    x = data[:, 0]
    if filename == "buffon": 
        err = data[:, 3]
        y = data[:, 2]
    else:
        y = data[:, 1]
        err = data[:, 2]
    plt.figure(figsize=(10, 7))
    if filename == "test_average": y_label = r"$<r>$"
    if filename == "test_sigma" : y_label = r"$<\sigma>$"
    if filename == "buffon" and flag == 0 : y_label = r"$<PI>$"
    if filename == "buffon" and flag == 1:
        y_label = r"<$\sigma$ Buffon>"
        plt.plot(x[1:], err[1:])
        last_value = err[-1]
    else:
        plt.errorbar(x, y, yerr=err, fmt='-', label=f'{filename}')
        last_value = y[-1]
    plt.axhline(y=true_value, color='r', linestyle='--', label='True Value')
    plt.axhline(y=last_value, color='g', linestyle='-', label='Last Value')
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.xlabel('n blocks')
    plt.ylabel(f"{y_label}")
    plt.title(f"{filename}")
    plt.legend()
    plt.show()

def plot_histogram(filename):
    data = np.loadtxt(os.path.join(result_dir, f"{filename}.dat"))
    plt.figure(figsize=(10, 7))
    plt.hist(data, bins=20, density=True, color='skyblue', edgecolor='black', alpha=0.7)
    plt.grid(True, linestyle='--', alpha=0.7)
    x_value = np.mean(data)
    devstd = np.std(data, ddof=1)
    plt.axvline(x=x_value, color='r', linestyle='-', label=r'$<X>$')
    plt.axvline(x=x_value - devstd, color='g', linestyle='--', linewidth= 1, label=r'$<X - \sigma>$')
    plt.axvline(x=x_value + devstd, color='g', linestyle='--', linewidth= 1, label=r'$<X + \sigma>$')
    plt.xlabel('X')
    plt.ylabel(r"$f(X)$")
    plt.title(f"{filename}")
    plt.legend()
    plt.show()

import os
import numpy as np
import matplotlib.pyplot as plt

def plot_histograms(filename):
    fig, axes = plt.subplots(nrows=2, ncols=2, figsize=(12, 8))
    axes_piatti = axes.flatten()
    colori = ['skyblue', 'dodgerblue', 'royalblue', 'navy']
    range_num = [1,2,10, 100]
    for i, num in enumerate(range_num):
        if i >= len(axes_piatti):
            break
            
        filepath = os.path.join(result_dir, f"{filename}_{num}.dat")
        data = np.loadtxt(filepath)
        
        ax = axes_piatti[i]
        if filename == "cauchy": ax.hist(data, bins=20, range=(-10, 10), density=True, color=colori[i], edgecolor='black', alpha=0.7)
        else: 
            ax.hist(data, bins=20, density=True, color=colori[i], edgecolor='black', alpha=0.7)
        x_value = np.mean(data)
        devstd = np.std(data, ddof=1)
        if filename != "cauchy":
            ax.axvline(x=x_value, color='r', linestyle='-', label=r'$<X>$')
            ax.axvline(x=x_value - devstd, color='g', linestyle='--', linewidth= 1, label=r'$<X - \sigma>$')
            ax.axvline(x=x_value + devstd, color='g', linestyle='--', linewidth= 1, label=r'$<X + \sigma>$')
        ax.set_title(filename, fontsize=11, fontweight='bold')
        ax.set_xlabel("X")
        ax.set_ylabel(r"$f(X)$")
        ax.legend()
        ax.grid(axis='y', linestyle='--', alpha=0.5)

    plt.tight_layout()
    plt.show()
        


