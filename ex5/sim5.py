import subprocess
import os
import shutil
import math
import numpy as np
import matplotlib.pyplot as plt


base_dir = "/home/andrea231202/magistrale/numerica/exercises/ex5"
result_dir = os.path.join(base_dir, "RESULTS")


def error(sum_prog, sum2_prog, n_block):
    N = n_block + 1
    if N <= 1:
        return 0.0
    
    variance = (sum2_prog / N) - (sum_prog / N)**2
    if variance < 0:
        variance = 0
        
    return math.sqrt(variance / (N - 1))



def data_block(M_block, orbital, distr):
    sum_prog = 0
    sum2_prog = 0
    
    data = np.loadtxt(os.path.join(result_dir, f"istantaneous_{orbital}_{distr}.dat"))
    x = data[:, 0]
    y = data[:, 1]
    z = data[:, 2]
    
    r = np.sqrt(x**2 + y**2 + z**2)
    L = len(x) // M_block 
    
    prog_mean_values = []
    prog_err_values = []
    
    for m in range(0, M_block):
        block_data = r[m * L : (m + 1) * L]
        mean_block = np.mean(block_data)
        
        sum_prog += mean_block
        sum2_prog += mean_block**2
        
        err_block = error(sum_prog, sum2_prog, m)
        current_prog_mean = sum_prog / (m + 1)
        
        prog_mean_values.append(current_prog_mean)
        prog_err_values.append(err_block)
        
    return np.array(prog_mean_values), np.array(prog_err_values)


def progressive_average(M_block, orbital, distr):
    ave_prog, err_prog = data_block(M_block, orbital, distr)
    blocks = np.arange(len(ave_prog))
    plt.figure(figsize=(12, 7))
    true_value = 0
    if orbital == 100: true_value = 1.5
    if orbital == 210: true_value = 5
    plt.errorbar(blocks, ave_prog, yerr=err_prog, color= 'navy', fmt='-', label='Progressive Value')
    plt.axhline(y=ave_prog[M_block-1], color='red', linestyle='-', label=f'Last Value = {ave_prog[M_block-1]:.4f}')
    plt.axhline(y=true_value, color='forestgreen', linestyle='-', label=f'True Value = {true_value:.4f}')
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.xlabel('blocks')
    plt.ylabel(f"prog<r>")
    plt.title(f"R progressive average (orbital: {orbital}, transition: {distr})", fontsize='20', fontstyle = 'italic')
    plt.legend()
    plt.show()

def plot_distribution(orbital, distr):
    data = np.loadtxt(os.path.join(result_dir, f"istantaneous_{orbital}_{distr}.dat"))
    x = data[:, 0]
    y = data[:, 1]
    z = data[:, 2]
    fig = plt.figure()
    ax = fig.add_subplot(projection='3d')
    ax.scatter(x, y, z, c=z, marker='.')
    ax.set_xlabel('x')
    ax.set_ylabel('y')
    ax.set_zlabel('z')
    ax.view_init(10, 30)
    plt.show()


def plot_acceptance(M_steps, orbital, distr):
    fig, axes = plt.subplots(nrows=1, ncols=2, figsize=(17, 6))
    data = np.loadtxt(os.path.join(result_dir, f"delta_50_percent_{orbital}_{distr}.dat"))
    y1 = data[:M_steps, 0]
    y2 = data[:M_steps, 1]
    x = np.arange(0, len(y1))
    true_value = 0.5
    axes[0].plot(x, y1, color= 'navy', linestyle='--' , label='Progressive Value')
    axes[0].axhline(y=y1[-1], color='red', linestyle='-', label=f'Last Value = {y1[-1]:.4f}')
    axes[0].axhline(y=true_value, color='forestgreen', linestyle='-', label=f'True Value = {true_value:.4f}')
    axes[0].grid(True, linestyle='--', alpha=0.7)
    axes[0].set_xlabel('steps')
    axes[0].set_ylabel(f"acceptance")
    axes[0].set_title(f"Acceptance Equilibration (orbital: {orbital}, transition: {distr})", fontsize='20', fontstyle = 'italic')
    axes[0].legend()
    axes[1].plot(x, y2, color= 'navy', linestyle='--' , label='Progressive Value')
    axes[1].axhline(y=y2[-1], color='red', linestyle='-', label=f'Last Value = {y2[-1]:.4f}')
    axes[1].grid(True, linestyle='--', alpha=0.7)
    axes[1].set_xlabel('steps')
    axes[1].set_ylabel(f"delta")
    axes[1].set_title(f"Equilibration Delta", fontsize='20', fontstyle = 'italic')
    axes[1].legend()
    plt.tight_layout()
    plt.show()

