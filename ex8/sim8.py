import subprocess
import os
import shutil
import math
import numpy as np
import matplotlib.pyplot as plt

base_dir = "/home/andrea231202/magistrale/numerica/exercises/ex8"
result_dir = os.path.join(base_dir, "RESULTS")
input_dir = os.path.join(base_dir, "INPUT")

#Differently form other last three exercises, here in the script python, there are only analysis tools, 
#this file does not contain commands to run simulation, all these are done by c++ simulator.
#here in the following there's the implementation of method wich elaborate data obtained from simulation

def graph_data_block():
    data = np.loadtxt(os.path.join(result_dir, "final_energy.dat"))
    blocks = data[:, 0]
    energy = data[:, 1]
    error = data[:, 2]
    plt.figure(figsize=(12, 7))
    plt.errorbar(blocks, energy, yerr=error, color='navy', fmt='.', label='Energy')
    plt.axhline(energy[-1], color='red', linestyle='--', label=f'Last Vlue: {energy[-1]:.4f}')
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.xlabel('N (blocks)')
    plt.ylabel("E")
    plt.title("Data Blocking: Energy", fontsize='20', fontstyle='italic')
    plt.legend()
    plt.show()


def to_trajectory():

    steps_per_T = None

    with open(os.path.join(input_dir, "input.sa"), "r") as f:
        for line in f:
            parts = line.split()
            if parts and parts[0] == "STEPS_SA":
                steps_per_T = int(parts[1])
                break

    data = np.loadtxt(os.path.join(result_dir, "SA_results.dat"))

    T = data[:, 0]
    mu = data[:, 1]
    sigma = data[:, 2]
    E = data[:, 3]

    unique_T = []
    mu_traj = []
    sigma_traj = []
    E_traj = []

    i = 0
    N = len(T)

    while i < N:
        current_T = T[i]
        block_end = min(i + steps_per_T, N)

        unique_T.append(current_T)

        mu_traj.append(np.mean(mu[i:block_end]))
        sigma_traj.append(np.mean(sigma[i:block_end]))
        E_traj.append(np.mean(E[i:block_end]))

        i += steps_per_T

    traj = np.column_stack((unique_T, mu_traj, sigma_traj, E_traj))

    np.savetxt(os.path.join(result_dir, "trajectory.dat"), traj,
               header="T mu sigma E", fmt="%.6f")

    return traj


def tajectory():
    data = to_trajectory()
    x = data[:, 1]
    y = data[:, 2]
    t = data[:, 0]
    plt.figure(figsize=(12, 7))
    sc = plt.scatter(x, y, c=t, cmap='coolwarm', s=50)
    cbar = plt.colorbar(sc)
    cbar.set_label('Temperature SA')
    plt.plot(x, y, color='gray', alpha=0.3) 
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.title('Trajectory of SA steps in params space', fontsize='20', fontstyle='italic')
    plt.xlabel('mu')
    plt.ylabel('sigma')
    plt.grid(True)
    plt.show()


def plot_funct_steps(quantity):
    data = to_trajectory()
    if quantity == "energy": 
        quant = data[:, 3]
        title = "Energy / T (SA)"
    if quantity == "mu": 
        quant = data[:, 1]
        title = "Mu / T (SA)"
    if quantity == "sigma": 
        quant = data[:, 2]
        title = "Sigma / T (SA)"
    N = len(quant) 
    x = np.arange(N) 
    plt.figure(figsize=(12, 7))  
    plt.plot(x, quant, color='blue')
    plt.axhline(quant[-1], color='red', linestyle='--', label=f'Last Vlue: {quant[-1]:.4f}') 
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.title(f'{title}', fontsize='20', fontstyle='italic')
    plt.xlabel('T')
    plt.ylabel(f'{quantity}(T)')
    plt.grid(True)
    plt.legend()
    plt.show()



def psi_distribution_theo():
    
    data = np.loadtxt("RESULTS/positions.dat")

    def psi_squared(x, mu, sigma):
        psi = np.exp(-(x - mu)**2 / (2 * sigma**2)) + np.exp(-(x + mu)**2 / (2 * sigma**2))
        return psi**2 / np.trapz(psi**2, x)

    with open(os.path.join(result_dir, "trajectory.dat"), "r") as f:
        lines = f.readlines()
        last_line = lines[-1].split() 
    
    last_line = [float(x) for x in last_line]
    mu_opt = last_line[1] 
    sigma_opt = last_line[2] 

    def Vpot(x):
        return (x**2 - 2.5)*x**2
    
    hbar = 1
    m = 1
    a = 10
    N = 1000 
    x = np.linspace(-a/2, a/2, N)
    dx = x[1] - x[0]
    V = Vpot(x)
    CDiff = np.diag(np.ones(N-1),-1)-2*np.diag(np.ones(N),0)+np.diag(np.ones(N-1),1)
    H = (-(hbar**2)*CDiff)/(2*m*dx**2) + np.diag(V)
    E,psi = np.linalg.eigh(H)
    psi = np.transpose(psi)
    psi = psi/np.sqrt(dx)
    scale = 0.3
    plt.figure(figsize=(12, 7))
    plt.plot(x,(psi[0])**2, color='navy', linestyle='-', label='Diagonalized Method')

    plt.hist(data, bins=100, density=True, alpha=0.6, color='skyblue', label='Metropolis Sampling')

    x_range = np.linspace(-2.5, 2.5, 1000)
    plt.plot(x_range, psi_squared(x_range, mu_opt, sigma_opt), color='red', lw=2, label='Theorical')

    plt.title('Distribution $|\Psi(x)|^2$', fontsize='20', fontstyle='italic')
    plt.xlabel('x')
    plt.ylabel('Probability')
    plt.legend()
    plt.grid(True)
    plt.show()


def plot_diagonal():

    data = np.loadtxt("RESULTS/positions.dat") 

    plt.figure(figsize=(12, 7))
    plt.hist(data, bins=100, density=True, alpha=0.6, color='skyblue', label='Metropolis Sampling')
    
    def Vpot(x):
        return (x**2 - 2.5)*x**2
    hbar = 1
    m = 1
    a = 10
    N = 1000 
    x = np.linspace(-a/2, a/2, N)
    dx = x[1] - x[0]
    V = Vpot(x)
    CDiff = np.diag(np.ones(N-1),-1)-2*np.diag(np.ones(N),0)+np.diag(np.ones(N-1),1)
    H = (-(hbar**2)*CDiff)/(2*m*dx**2) + np.diag(V)
    E,psi = np.linalg.eigh(H)
    psi = np.transpose(psi)
    psi = psi/np.sqrt(dx)
    scale = 0.3
    plt.plot(x,(psi[0])**2, color='navy', linestyle='-', label='Diagonalized Method')
    plt.title("Probabilities")
    plt.xlabel("x")
    plt.grid(True)
    #plt.xlim((-3,3))
    #plt.ylim((-0.6,0.6))
    plt.legend()
    plt.show()