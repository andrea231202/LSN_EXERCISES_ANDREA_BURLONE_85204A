#DEFININNG SOM FUNCTIONS FOR THE SCRIPT OF SIMULATION

## usefull libraries
import subprocess
import os
import shutil
import math



## Base path
base_dir = "/home/andrea231202/magistrale/numerica/exercises/ex7"
simulator_dir = os.path.join(base_dir, "NSL_SIMULATOR")
source_dir = os.path.join(simulator_dir, "SOURCE")
input_dir = os.path.join(simulator_dir, "INPUT")
output_dir = os.path.join(simulator_dir, "OUTPUT")
result_dir = os.path.join(base_dir, "RESULTS")

# ============================= COMMANDS TO RUN SIMULATION =======================================
## function to modify input.dat to pass to simulator
def set_input(temp, simulation_type, n_step, n_block, delta, restart):

    os.makedirs(input_dir, exist_ok=True)

    lines = [
        f"SIMULATION_TYPE {simulation_type}",
        f"RESTART {restart}",
        f"TEMP {temp:.2f}",
        "NPART 108",
        "RHO 0.8",
        "R_CUT 2.5",
        f"DELTA {delta}",
        f"NBLOCKS {n_block}",
        f"NSTEPS {n_step}",
        "ENDINPUT"
    ]

    with open(os.path.join(input_dir, "input.dat"), "w") as f:
        f.write("\n".join(lines) + "\n")


## function to move file of a single simulation from NSL_SIMULATOR/OUTPUT to RESULT/
def save_files(file_list, method, phase):
    
    folder_source = output_dir
   
    if phase == 'equilibration':
        folder_destination = os.path.join(result_dir, method, "EQUILIBRATION")
    else:
        folder_destination = os.path.join(result_dir, method, "PRODUCTION")

    os.makedirs(folder_destination, exist_ok=True)

    for filename in file_list:
        src = os.path.join(folder_source, f"{filename}.dat")
        dst = os.path.join(folder_destination, f"{filename}.dat")

        if os.path.exists(src):
            shutil.copy(src, dst)

    
## function to read last value of file.dat
def read_last_delta(filename, algorithm):

    os.makedirs(result_dir, exist_ok=True)


    with open(os.path.join(result_dir, f'{algorithm}/EQUILIBRATION', f"{filename}.dat"), "r") as f:
        lines = f.readlines()

    last_line = lines[-1].strip()
    columns = last_line.split()
    last_delta = float(columns[-1])

    return last_delta

## function to run a single simulation/equilibration with respective labels.
## For the case of metropolis, tere's the call of the method wich optimizes acceptance, 
## to run equilibration use phase 'equilibration'(restart 0), for simulation use phase 'simulation'(restart 1)
## In verlet's case the acceptance is always 100 percent, so there is no need to finda the optimal delta,
## in this case both phases are called in only one call, becaouse the restart 1 gave some problem, by calling one equilibration one can
## count the numbre of step wich can be jumped and then by calling simulation remembre to use the number of blocks of equilibration + simulation
def run_simulation(temp, algorithm, file_list, n_steps, n_blocks, delta, phase):
    sim_type = 1 if algorithm == 'metropolis' else 0
    restart = 0 if phase == "equilibration" else 1
    blocks = 1 if phase == "equilibration" else n_blocks
    ##thi becouse the restart for the case of MD by Verlet is not organized okay, so the chance is to ri_done the simulation 
    ## with numebre of step till equilibration tplus step of simul<tion, than plotting only the simulation step 
    if sim_type == 0: restart = 0
    
    sim_exe = os.path.join(source_dir, "simulator.exe")
    
    set_input(temp, sim_type, n_steps, n_blocks, delta, restart)

    properties_path = os.path.join(input_dir, "properties.dat")
    if not os.path.exists(properties_path):
        with open(properties_path, "w") as f:
            f.write("0 0 0\n")

    print(f"\n--- {phase.upper()} | {algorithm} | T={temp} | STEPS={n_steps} ---")

    subprocess.run([sim_exe], check=True, cwd=source_dir)

    save_files(file_list, algorithm, phase)
     
    if phase == 'equilibration' and algorithm == 'metropolis':
        new_delta = read_last_delta("delta_function", algorithm)
        return new_delta


# ============================= EXERCISE 7.1 - 7.2 =======================================
import matplotlib.pyplot as plt
import numpy as np

## function to graph equilibration total energy (extendeed in the case of other quantities)
def graph_datablocking(filename, algorithm, phase, jumped_step):
    if filename == 'temperature': quantity = 'T'
    if filename == 'pressure': quantity = 'P'
    if filename == 'total_energy': quantity = 'Total Energy'
    if filename == 'potential_energy': quantity = 'Ep'
    if filename == 'delta_function': quantity = 'delta'
    if phase == 'equilibration': data = np.loadtxt(f"RESULTS/{algorithm}/EQUILIBRATION/{filename}.dat")
    if phase == 'simulation': data = np.loadtxt(f"RESULTS/{algorithm}/PRODUCTION/{filename}.dat")
    x = data[jumped_step:, 0]
    y = data[jumped_step:, 2]
    err = data[jumped_step:, 3]
    plt.figure(figsize=(15, 10))
    plt.errorbar(x, y, yerr=err, fmt='-')
    plt.axhline(y[-1], color='red', linestyle='--', label= f"Last Value: {y[-1]:.4f} ")
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.xlabel("N ")
    plt.ylabel(f"{quantity}")
    plt.title(f"{quantity} Equilibration", fontsize= '20', fontstyle='italic')
    plt.legend()
    plt.show()

## function to graph istant value of potential energy to compute autocorrelation e choose the length of blocks
def graph_istant_penergy( algorithm, jumped_step):
    data = np.loadtxt(f"RESULTS/{algorithm}/PRODUCTION/istant_penergy.dat")
    y = data[jumped_step:,2]
    x = np.arange(len(y))
    plt.figure(figsize=(15,10))
    plt.plot(x, y, color="navy", linestyle='-', label = 'Istant Potential Energy' )
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.xlabel("t")
    plt.ylabel(r"Ep(t)")
    plt.title("Istant Ep", fontsize= '20', fontstyle= 'italic')
    plt.legend()
    plt.show()


## Autocorrelation function to fix length of blocks
def autocorrelation(istant_values, lags):
    x = istant_values
    n = len(x)
    mean = np.mean(x)
    var = np.var(x)
    x = x - mean
    res = [np.dot(x[:n-t], x[t:]) / (n-t) / var for t in lags]
    return res

## function to calculate the uncertaintes
def error(sum, sum2, n_block):
    if n_block <= 1:
        return 0.0
    
    variance = (sum2 / n_block) - (sum / n_block)**2
    
    if variance < 0:
        variance = 0
        
    return math.sqrt(variance / (n_block - 1))

##data block method in script python, starting from a vector of istant quantities
def data_block(M_block, vector_values, algorithm, quantity):

    sum_prog = 0
    sum2_prog = 0
    L_0 = 0
    L = len(vector_values) // M_block

    out_path = f'{result_dir}/{algorithm}/{M_block}_blocks'
    os.makedirs(out_path, exist_ok=True)
    file_path = os.path.join(out_path, f'{quantity}.dat')

    with open(file_path, 'a') as f:

        for m in range(1, M_block + 1):
            data = vector_values[L_0:L_0 + L]
            mean_block = np.mean(data)
            sum_prog += mean_block 
            sum2_prog += mean_block*mean_block
            err_block = error(sum_prog, sum2_prog, m)

            f.write(f"{m:<10} {mean_block:<20.8f} {sum_prog/m:<20.8f} {err_block:<20.8f}\n")

            L_0 += L

## function to fiand the error relative to the last block
def read_last_err(algorithm, M_block, quantity):
    in_path = f'{result_dir}/{algorithm}/{M_block}_blocks'
    os.makedirs(in_path, exist_ok=True)
    file_path = os.path.join(in_path, f'{quantity}.dat')
    
    with open(file_path, 'r') as f:
        lines = f.readlines()

    last_line = lines[-1].strip()
    columns = last_line.split()
    last_delta = float(columns[3])

    return last_delta    

##functions of parameters of the grap in the case of uncertaintes
def graph_data_err(err, err_err, L):
    plt.figure(figsize=(15, 10))
    plt.errorbar(L, err, yerr=err_err, fmt='.')
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.xscale('log')
    plt.xlabel("L")
    plt.ylabel(f"sigma")
    plt.title(f"Uncertainty", fontsize='20', fontstyle='italic')
    plt.show()

##function wich data-blocks as a function of the length of the single block, and the graphs the behaviour of the uncertintes as a function of L
def plot_data_block_err(algorithm, M_block_array, quantity):

    mean_dir =os.path.join(result_dir, f'{algorithm}', 'PRODUCTION')
    istant_penergy = np.loadtxt(f'{mean_dir}/{quantity}.dat', usecols=2)

    n_steps_tot = len(istant_penergy)
    n_test = len(M_block_array)
    err_vec = np.empty(n_test)
    err_err_vec = np.empty(n_test)
    L_vec = np.empty(n_test)
    
    for i, m in enumerate(M_block_array):
       data_block(m, istant_penergy, algorithm, quantity)
       err_vec[i] = read_last_err(algorithm, m, quantity )
       err_err_vec[i] = err_vec[i] / np.sqrt(2 * (m - 1))
       L_vec[i] = n_steps_tot // m 

    graph_data_err(err_vec, err_err_vec, L_vec)


# ============================= EXERCISE 7.3 - 7.4 =======================================

##function to plot (two side by side graphs) of the radial distribution function
def plot_algo_block_gofr(algorithm, ax):
    mean_dir = os.path.join(result_dir, f'{algorithm}', 'PRODUCTION')
    quant = np.loadtxt(f'{mean_dir}/gofr.dat')
    x = quant[:, 0]
    quantit = quant[:, 1]
    err = quant[:, 2]
    
    ax.errorbar(x, quantit, yerr=err, fmt='-', label=f'{algorithm}')
    ax.grid(True, linestyle='--', alpha=0.7)
    ax.set_xlabel("r")
    ax.set_ylabel("dr")
    ax.set_title(f"GOFR {algorithm}", fontsize='20', fontstyle='italic')
    ax.legend()

##function that compairs gofr of both algorithms
def plot_gofr_comparison():
    fig, axes = plt.subplots(1, 2, figsize=(17, 7))
    
    plot_algo_block_gofr('metropolis', axes[0])
    plot_algo_block_gofr('verlet', axes[1])
    
    plt.tight_layout()
    plt.show()

##function to plot (two side by side graphs) of some quantities of the simulation (data blocking)
def plot_data_block(algorithm, quantity, ax):
    mean_dir = os.path.join(result_dir, f'{algorithm}', 'PRODUCTION')
    quant = np.loadtxt(f'{mean_dir}/{quantity}.dat')
    x = quant[:, 0]
    quantit = quant[:, 2]
    err = quant[:, 3]
    if quantity == 'potential_energy': lab = 'U/N'
    if quantity == 'pressure': lab = 'P'
    ax.errorbar(x, quantit, yerr=err, color= 'navy',fmt='-', label=f'{algorithm}')
    ax.axhline(quantit[-1], color='red', linestyle='--', label = f'Last value: {quantit[-1]:.4f} ')
    ax.grid(True, linestyle='--', alpha=0.7)
    ax.set_xlabel("N (blocks)")
    ax.set_ylabel(lab)
    ax.set_title(f"{quantity} {algorithm}", fontsize='20', fontstyle='italic')
    ax.legend()

##function to compare data_blocking of some quantity
def plot_quantity_comparison(quantity):
    fig, axes = plt.subplots(1, 2, figsize=(17, 7))

    plot_data_block('metropolis', quantity, axes[0])
    plot_data_block('verlet', quantity, axes[1])

    plt.tight_layout()
    plt.show()