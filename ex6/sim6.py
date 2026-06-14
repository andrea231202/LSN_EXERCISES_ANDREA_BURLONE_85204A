## usefull libraries
import subprocess
import numpy as np
import os
import shutil
import matplotlib.pyplot as plt


## Base path
base_dir = "/home/andrea231202/magistrale/numerica/exercises/ex6"
simulator_dir = os.path.join(base_dir, "NSL_SIMULATOR")
source_dir = os.path.join(simulator_dir, "SOURCE")
input_dir = os.path.join(simulator_dir, "INPUT")
output_dir = os.path.join(simulator_dir, "OUTPUT")
result_dir = os.path.join(base_dir, "RESULTS")
temp_dir = os.path.join(result_dir, 'TEMP')


def set_input(temp, simulation_type, n_step, n_block, field, restart, delta):

    os.makedirs(input_dir, exist_ok=True)

    lines = [
        f"SIMULATION_TYPE {simulation_type} 1.00 {field:.2f}",
        f"RESTART {restart}",
        f"TEMP {temp:.2f}",
        "NPART 50",
        "RHO 1.0",
        "R_CUT 0.0",
        f"DELTA {delta}",
        f"NBLOCKS {n_block}",
        f"NSTEPS {n_step}",
        "ENDINPUT"
    ]

    with open(os.path.join(input_dir, "input.dat"), "w") as f:
        f.write("\n".join(lines) + "\n")


def save_files(file_list, method, field, temp, flag_equilibration):

    folder_source = output_dir

    base_sim_dir = os.path.join(result_dir, f"{method}_{field:.2f}")
    os.makedirs(base_sim_dir, exist_ok=True)

    folder_destination = None
    folder_destination_total_energy = None
    folder_destination_delta_function = None

    if flag_equilibration == 'equilibration' and method == 'metropolis':
        folder_destination_total_energy = os.path.join(base_sim_dir,f'EQUILIBRATION/total_energy')


    if flag_equilibration == 'equilibration' and method == 'gibbs':
        folder_destination_total_energy = os.path.join(base_sim_dir, f'EQUILIBRATION/total_energy')

    if flag_equilibration == 'simulation':
        folder_destination = os.path.join(base_sim_dir, f"SIMULATION/T_{temp:.1f}")

    if folder_destination:
        os.makedirs(folder_destination, exist_ok=True)
    if folder_destination_total_energy:
        os.makedirs(folder_destination_total_energy, exist_ok=True)
    if folder_destination_delta_function:
        os.makedirs(folder_destination_delta_function, exist_ok=True)

    for filename in file_list:

        src = os.path.join(folder_source, f"{filename}.dat")

        if not os.path.exists(src):
            continue

        if filename == 'total_energy' and folder_destination_total_energy:
            dst = os.path.join(folder_destination_total_energy, f"T_{temp}_{filename}.dat")

        elif filename == 'delta_function' and folder_destination_delta_function:
            dst = os.path.join(folder_destination_delta_function, f"T_{temp}_{filename}.dat")

        elif flag_equilibration == 'simulation' and folder_destination:
            dst = os.path.join(folder_destination, f"{filename}.dat")

        else:
            continue

        if os.path.exists(dst):
            os.remove(dst)

        shutil.copy(src, dst)


def read_last_delta(filename, algorithm, field):

    path = os.path.join(
        result_dir,
        f'{algorithm}_{field:.2f}',
        'EQUILIBRATION/temp_delta_function',
        f"{filename}.dat"
    )

    if not os.path.exists(path):
        return None

    with open(path, "r") as f:
        lines = f.readlines()

    if len(lines) == 0:
        return None

    return float(lines[-1].split()[-1])


def run_simulation(temp, algorithm, field, file_list, n_steps, n_blocks, delta, phase):

    sim_type = 2 if algorithm == 'metropolis' else 3
    restart = 0 if phase == "equilibration" else 1

    sim_exe = os.path.join(source_dir, "simulator.exe")

    set_input(temp, sim_type, n_steps, n_blocks, field, restart, delta)

    properties_path = os.path.join(input_dir, "properties.dat")
    if not os.path.exists(properties_path):
        with open(properties_path, "w") as f:
            f.write("""TOTAL_ENERGY
MAGNETIZATION
SPECIFIC_HEAT
SUSCEPTIBILITY
ENDPROPERTIES
""")

    subprocess.run([sim_exe], check=True, cwd=source_dir)

    save_files(file_list, algorithm, field, temp, phase)

    if phase == 'equilibration' and algorithm == 'metropolis':
        new_delta = read_last_delta("delta_function", algorithm, field)
        return delta if new_delta is None else new_delta



#functions that create e file with te results of simulation at each temeperature
def cout_temp_quantity(quantity, method, field):

    temperature = np.arange(0.5, 2.1, 0.1)

    destination = os.path.join(temp_dir, f'{method}_{field:.2f}')
    os.makedirs(destination, exist_ok=True)

    output_file = os.path.join(destination, f'temp_{quantity}.dat')
    if os.path.exists(output_file):
        os.remove(output_file)

    with open(output_file, 'a') as f_new:

        for i, t in enumerate(temperature):
        
            source = os.path.join(result_dir, f'{method}_{field:.2f}/SIMULATION/T_{t:.1f}/{quantity}.dat')
            if not os.path.exists(source):
                continue

            with open(source, 'r') as f:
                lines = f.readlines()
                if not lines:
                    continue
                last_line = lines[-1].strip()
        
            f_new.write(f'{t:.1f}        {last_line}\n')

# function to organize the temperature in a way that can be taken and brought to plotting quantity as function of T
def organize_temp(file_list, method, field):

    for quantity in file_list:
        cout_temp_quantity(quantity, method, field)


# function to graph the behaviour of total_energy for equilibration
def graph_equilibration(method, field, temp):
    data = np.loadtxt(f"RESULTS/{method}_{field:.2f}/EQUILIBRATION/total_energy/T_{temp:.1f}_total_energy.dat")
    x = data[:, 0]
    y = data[:, 2]
    err = data[:, 3]
    plt.figure(figsize=(12,7))
    plt.errorbar(x, y, yerr=err, fmt='-', label='graph')
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.xlabel("n")
    plt.ylabel(r"<U>")
    plt.title("Graphs")

# function to graph specific quantity, alghoritm and numerical value of external field
def graph(method, quantity, field):
    
    data = np.loadtxt(f"RESULTS/TEMP/{method}_{field:.2f}/temp_{quantity}.dat")
    x = data[:, 0]
    y = data[:, 3]
    err = data[:, 4]
    if method == 'metro': colors = 'navy'
    else: colors = 'green'
    plt.errorbar(x, y, yerr=err,  color= colors, fmt='-', label=f'{method} curve')
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.xlabel("T")
    


# function wich contains the theoretical behaviour of all quantities (for fit)
def theo_behavior(quantity):
    points=100
    T = np.linspace(0.5,2.0,num=points)
    beta = 1/T
    J = 1.0
    Ns = 50
    th = np.tanh(J/T)
    thN= th**Ns
    ch = 1/th
    if quantity == 'total_energy':
        e = -J*( th + ch*thN )/( 1 + thN )
        plt.plot(T, e)
    if quantity == 'specific_heat':
        heat=((beta*J)**2)*(((1+thN+(Ns-1)*(th**2)+(Ns-1)*(ch**2)*thN)/(1+thN))-Ns*((th+ch*thN)/(1+thN))**2)
        plt.plot(T, heat)
    if quantity == 'magnetization':
        h=0.02 #external field
        b = 1/T
        l1 = np.exp(b*J)*np.cosh(b*h)+np.sqrt(np.exp(2*b*J)*np.cosh(b*h)*np.cosh(b*h)-2*np.sinh(2*b*J))
        l2 = np.exp(b*J)*np.cosh(b*h)-np.sqrt(np.exp(2*b*J)*np.cosh(b*h)*np.cosh(b*h)-2*np.sinh(2*b*J))
        Z = l1**Ns + l2**Ns
        M = (np.exp(b*J)*np.sinh(b*h)*((l1**(Ns-1))*(1+np.exp(b*J)*np.cosh(b*h)/np.sqrt(np.exp(2*b*J)*np.cosh(b*h)*np.cosh(b*h)-2*np.sinh(2*b*J))) 
            + (l2**(Ns-1))*(1-np.exp(b*J)*np.cosh(b*h)/np.sqrt(np.exp(2*b*J)*np.cosh(b*h)*np.cosh(b*h)-2*np.sinh(2*b*J)))))/(Z)
        plt.plot(T, M)
    if quantity == 'susceptibility':
        X = beta*np.exp(2*beta*J)*(1-thN)/(1+thN)
        plt.plot(T, X, color="red", linestyle="-", label="Theoretical Values")       
    plt.legend()


def comparison_alghoritm_graph(quantity, field):
    if quantity == "magnetization": 
        title = "Magnetization"
        ylabel = "M"
    if quantity == "susceptibility":
        title = "Susceptibility"
        ylabel = "X"
    if quantity == "specific_heat":
        title = "Specific Heat"
        ylabel = "Cv"
    if quantity == "total_energy":
        title = "Total Energy"
        ylabel = "E"

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

    plt.sca(ax1)

    graph('gibbs', quantity, field)
    graph('metropolis', quantity, field)
    theo_behavior(quantity)
    ax1.grid(True, linestyle='--', alpha=0.7)
    ax1.set_xlabel("T")
    ax1.set_ylabel(ylabel)
    ax1.set_title(f"{title}", fontsize='20', fontstyle='italic')

    data_g = np.loadtxt(
        f"RESULTS/TEMP/gibbs_{field:.2f}/temp_{quantity}.dat"
    )

    data_m = np.loadtxt(
        f"RESULTS/TEMP/metropolis_{field:.2f}/temp_{quantity}.dat"
    )

    T = data_g[:, 0]

    y_g = data_g[:, 3]
    err_g = data_g[:, 4]

    y_m = data_m[:, 3]
    err_m = data_m[:, 4]

    beta = 1/T
    J = 1.0
    Ns = 50

    th = np.tanh(J/T)
    thN = th**Ns
    ch = 1/th

    if quantity == 'total_energy':

        y_th = -J*(th + ch*thN)/(1 + thN)

    elif quantity == 'specific_heat':

        y_th = ((beta*J)**2) * (
            ((1 + thN + (Ns-1)*(th**2)
            + (Ns-1)*(ch**2)*thN)/(1 + thN))
            - Ns*((th + ch*thN)/(1 + thN))**2
        )

    elif quantity == 'magnetization':

        h = 0.02

        l1 = (np.exp(beta*J)*np.cosh(beta*h)
              + np.sqrt(np.exp(2*beta*J)
              * np.cosh(beta*h)**2
              - 2*np.sinh(2*beta*J)))

        l2 = (np.exp(beta*J)*np.cosh(beta*h)
              - np.sqrt(np.exp(2*beta*J)
              * np.cosh(beta*h)**2
              - 2*np.sinh(2*beta*J)))

        Z = l1**Ns + l2**Ns

        y_th = (
            np.exp(beta*J)
            * np.sinh(beta*h)
            * (
                (l1**(Ns-1))
                * (
                    1
                    + np.exp(beta*J)
                    * np.cosh(beta*h)
                    / np.sqrt(
                        np.exp(2*beta*J)
                        * np.cosh(beta*h)**2
                        - 2*np.sinh(2*beta*J)
                    )
                )
                + (l2**(Ns-1))
                * (
                    1
                    - np.exp(beta*J)
                    * np.cosh(beta*h)
                    / np.sqrt(
                        np.exp(2*beta*J)
                        * np.cosh(beta*h)**2
                        - 2*np.sinh(2*beta*J)
                    )
                )
            )
        ) / Z

    elif quantity == 'susceptibility':

        y_th = beta*np.exp(2*beta*J)*(1-thN)/(1+thN)

    diff_g = y_g - y_th
    diff_m = y_m - y_th

    ax2.errorbar(
        T, diff_g,
        yerr=err_g, color='navy',
        fmt='-',
        label='Gibbs - Theory'
    )

    ax2.errorbar(
        T, diff_m,
        yerr=err_m, color = 'green',
        fmt='-',
        label='Metropolis - Theory'
    )

    ax2.axhline(0, linestyle='--')
    ax2.grid(True, linestyle='--', alpha=0.7)
    ax2.set_xlabel("T")
    ax2.set_ylabel("Difference")
    ax2.set_title("Difference from theory", fontsize="20", fontstyle= "italic")
    ax2.legend()

    plt.tight_layout()
    plt.show()

