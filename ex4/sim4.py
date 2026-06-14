## usefull libraries
import subprocess
import numpy as np
import os
import shutil
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D



## Base path
base_dir = "/home/andrea231202/magistrale/numerica/exercises/ex4"
simulator_dir = os.path.join(base_dir, "NSL_SIMULATOR")
source_dir = os.path.join(simulator_dir, "SOURCE")
input_dir = os.path.join(simulator_dir, "INPUT")
output_dir = os.path.join(simulator_dir, "OUTPUT")
result_dir = os.path.join(base_dir, "RESULTS")
temp_dir = os.path.join(result_dir, 'TEMP')

plt.rcParams.update(plt.rcParamsDefault)


def set_input(temp, simulation_type, n_step, n_block, restart, delta):

    os.makedirs(input_dir, exist_ok=True)
    if restart == 0: shutil.copyfile(os.path.join(input_dir, "CONFIG/config.fcc"), os.path.join(input_dir, "CONFIG/config.xyz"))

    lines = [
        f"SIMULATION_TYPE {simulation_type}",
        f"RESTART {restart}",
        f"TEMP {temp:.2f}",
        "NPART 108",
        "RHO 0.05",
        "R_CUT 5.0",
        f"DELTA {delta}",
        f"NBLOCKS {n_block}",
        f"NSTEPS {n_step}",
        "ENDINPUT"
    ]

    with open(os.path.join(input_dir, "input.dat"), "w") as f:
        f.write("\n".join(lines) + "\n")



def save_pofv(base_sim_dir, n_blocks):
    pofv_dir = os.path.join(output_dir, 'POFV')
    folder_source = pofv_dir
   
    pofv_destination = os.path.join(base_sim_dir, 'POFV')
    os.makedirs(pofv_destination, exist_ok=True)

    folder_destination = None

    folder_destination = pofv_destination

    for i in range(1, n_blocks + 1):
        src = os.path.join(folder_source, f"pofv{i}.dat")

        if not os.path.exists(src):
            continue
        
        dst = os.path.join(folder_destination, f"pofv{i}.dat")

        if os.path.exists(dst):
            os.remove(dst)

        shutil.copy(src, dst)

    

def save_files(file_list, restart, n_blocks):

    folder_source = output_dir
    if restart == 0: 
        base_sim_dir = os.path.join(result_dir, "DIRECT_TIME")
        os.makedirs(base_sim_dir, exist_ok=True)
    elif restart == 1:
        base_sim_dir = os.path.join(result_dir, "INVERSE_TIME")
        os.makedirs(base_sim_dir, exist_ok=True)

    folder_destination = None
    
    folder_destination = base_sim_dir


    for filename in file_list:

        src = os.path.join(folder_source, f"{filename}.dat")

        if not os.path.exists(src):
            continue
        
        dst = os.path.join(folder_destination, f"{filename}.dat")

        if os.path.exists(dst):
            os.remove(dst)

        shutil.copy(src, dst)
    
    save_pofv(base_sim_dir, n_blocks)





def run_simulation(temp, file_list, n_steps, n_blocks, restart, delta, n_bins ):

    sim_exe = os.path.join(source_dir, "simulator.exe")

    set_input(temp, 0, n_steps, n_blocks, restart, delta)

    if restart == 1:
        shutil.copy(os.path.join(output_dir, "CONFIG/config.xyz"), os.path.join(input_dir, "CONFIG/config.xyz"))
        shutil.copy(os.path.join(output_dir, "CONFIG/conf-1.xyz"), os.path.join(input_dir, "CONFIG/conf-1.xyz"))

    properties_path = os.path.join(input_dir, "properties.dat")
    if not os.path.exists(properties_path):
        with open(properties_path, "w") as f:
            f.write(F"""TOTAL_ENERGY
POTENTIAL_ENERGY
KINETIC_ENERGY
PRESSURE
TEMPERATURE
POFV                {n_bins}             
""")
        
    subprocess.run([sim_exe], check=True, cwd=source_dir)

    save_files(file_list, restart, n_blocks)



def plot_data_block(quantity, restart):
    if restart == 0:
        time_dir = 'DIRECT_TIME'
        dir = os.path.join(result_dir, time_dir)
    if restart == 1:
        time_dir = 'INVERSE_TIME'
        dir = os.path.join(result_dir, time_dir)
    
    data = np.loadtxt(f'{dir}/{quantity}.dat')

    x = data[:, 0]
    y = data[:, 2]
    err = data[:, 3]
    plt.figure(figsize=(12, 7))
    plt.errorbar(x, y, yerr=err, color="navy", fmt='-', label=f'{quantity}_{time_dir}')
    plt.axhline(y=y[-1], color='red', linestyle='-', label=f'Last Value = {y[-1]:.4f}')
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.xlabel('N (blocks)')
    plt.ylabel(fr"$<{quantity}>$")
    plt.title(f"{quantity} progressive average", fontsize='20', fontstyle='italic')
    plt.legend()
    plt.show()



def plot_data_block_in(quantity, ax, restart):
    if quantity == "temperature": 
        title = "Temperature"
    if quantity == "total_energy": 
        title = "Total Energy"
    if quantity == "kinetic_energy": 
        title = "Kinetic Energy"
    if quantity == "potential_energy": 
        title = "Potential Energy"
    if quantity == "pressure": 
        title = "Pressure"
        
    if restart == 0:
        time_dir = 'DIRECT_TIME'
        dir = os.path.join(result_dir, time_dir)
    if restart == 1:
        time_dir = 'INVERSE_TIME'
        dir = os.path.join(result_dir, time_dir)
    
    data = np.loadtxt(f'{dir}/{quantity}.dat')

    x = data[:, 0]
    y = data[:, 2]
    err = data[:, 3]

    ax.errorbar(x, y, yerr=err, color='navy', fmt='-', label=f'{time_dir}')
    ax.axhline(y[-1], color='r', linestyle='--', label=f'Final Value: {y[-1]:.4f}')
    ax.grid(True, linestyle='--', alpha=0.7)
    ax.set_xlabel("N (blocks)")
    ax.set_ylabel(f"{title}")
    ax.set_title(f"{title}", fontsize='20', fontstyle='italic')
    ax.legend()


def plot_data_block_comparison(quantity):
    fig, axes = plt.subplots(1, 2, figsize=(20,  8))    
    plot_data_block_in(quantity, axes[0], 0)
    plot_data_block_in(quantity, axes[1], 1)

    plt.tight_layout()
    plt.show()


def plot_M_B_convergence(n_blocks, restart, base_name="pofv", colonna_altezza=2):
    blocks_list = []
    bins_list = []
    length_list = []

    time_dir = 'DIRECT_TIME' if restart == 0 else 'INVERSE_TIME'
    source = os.path.join(result_dir, time_dir, 'POFV')

    for i in range(1, n_blocks + 1):
        filename = f"{source}/{base_name}{i}.dat"
        try:
            data = np.loadtxt(filename)
            bins = data[:, 0]
            length = data[:, colonna_altezza]
            
            bins_list.append(bins)
            length_list.append(length)
            blocks_list.append(np.full_like(bins, i))
        except:
            continue

    X = np.array(blocks_list)
    Y = np.array(bins_list)
    Z = np.array(length_list)

    fig = plt.figure(figsize=(17, 12))
    ax = fig.add_subplot(111, projection='3d')
    
    surf = ax.plot_surface(X, Y, Z, cmap='magma', edgecolor='none', alpha=0.7)

    ax.view_init(elev=30, azim=-30) 

    ax.set_xlabel('Block')
    ax.set_ylabel('Bin (v)')
    ax.set_zlabel('P(v)')
    
    fig.colorbar(surf, ax=ax, shrink=0.5, aspect=10)
    plt.show()



def plot_single_pofv(num_block, plt, restart):
    if restart == 0: time_dir = os.path.join(result_dir, 'DIRECT_TIME')
    if restart == 1: time_dir = os.path.join(result_dir, 'INVERSE_TIME')
    dir = os.path.join(time_dir, 'POFV')
    data = np.loadtxt(f'{dir}/pofv{num_block}.dat')
    x = data[:,0]
    y = data[:,2]
    err = data[:,3]
    plt.errorbar(x, y, yerr=err, fmt='-', label=f'Block {num_block}')



def plot_pofv_comparison(block_list, restart):
    plt.figure(figsize=(12, 7))

    v_theo = np.linspace(0, 7.5, 100)
    sigma = np.sqrt(2.0)
    pdf_theo = np.sqrt(2/np.pi) * (1/sigma**3) * v_theo**2 * np.exp(-v_theo**2 / (2*sigma**2))
    plt.plot(v_theo, pdf_theo, color='black', linestyle='--', linewidth=2, label='Maxwell-Boltzmann (Theo)')
    
    for i in block_list:
        plot_single_pofv(i, plt, restart)
    
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.xlabel("v")
    plt.ylabel("P(v)")
    plt.title(f"POFV Comparison - {'DIRECT' if restart == 0 else 'INVERSE'}")
    plt.legend()
    plt.show()