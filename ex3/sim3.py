import numpy as np
import os
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from scipy.optimize import curve_fit

## Base path
base_dir = "/home/andrea231202/magistrale/numerica/exercises/ex3"
result_dir = os.path.join(base_dir, "RESULTS")


def graph_data_blocking(filename):
    fig, axes = plt.subplots(nrows=1, ncols=2, figsize=(17, 6))
    
    data = np.loadtxt(os.path.join(result_dir, f"{filename}.dat"))
    x = data[:, 0]
    y = data[:, 1]
    err = data[:, 2]
    
    ax0 = axes[0]
    ax1 = axes[1]
    th_values = [14.9759, 5.4595]
    true_value = 0
    
    if filename in ["call_analytic", "call_numerical"]:  
        ylabel = "CALL[S(0), 0]"
        true_value = th_values[0]
        if filename == "call_analytic": title = "Call Analytic"
        else: title = "Call Numerical"
    else: 
        ylabel = "PUT[S(0), 0]"
        true_value = th_values[1]
        if filename == "put_analytic": title = "Put Analytic"
        else: title = "Put Numerical"
    
    ax0.errorbar(x, y, yerr=err, fmt='.', color='blue', label=f'{filename}')
    ax0.grid(True, linestyle='--', alpha=0.7)
    ax0.axhline(y=y[-1], color='g', linestyle='-', label=f'Last Value: {y[-1]:.4f}')
    ax0.axhline(y=true_value , color='red', linestyle='--', label=f'True Value: {true_value:.4f}')
    ax0.set_xlabel('N (Blocks)')
    ax0.set_ylabel(ylabel)
    ax0.set_title(f"{title} Price", fontsize="20", fontstyle='italic')
    ax0.legend()
    
    ax1.plot(x, err, '.', color='blue', label='Data points')
    
    def model(n, A):
        return A / np.sqrt(n)
    
    x_fit = x[1:]
    err_fit = err[1:]
    
    popt, pcov = curve_fit(model, x_fit, err_fit)
    A_best = popt[0] 
    
    x_curve = np.linspace(x_fit[0], x_fit[-1], 200)
    y_curve = model(x_curve, A_best)
    
    ax1.plot(x_curve, y_curve, color='red', linestyle='--', 
             label=f'Fit: $A/\\sqrt{{N}}$ ($A$={A_best:.4f})')
    ax1.axhline(y=err_fit[-1], color='forestgreen', linestyle='-', label=f'Last Value: {err_fit[-1]:.4f}')
    ax1.grid(True, linestyle='--', alpha=0.7)
    ax1.set_xlabel('N (Blocks)')
    ax1.set_ylabel(r"$\sigma$")
    ax1.set_title(f"{title} Uncertainty", fontsize="20", fontstyle='italic')
    ax1.legend()
    
    plt.tight_layout()
    plt.show()

import os
import numpy as np
import matplotlib.pyplot as plt

def graph_db_comparison(result_dir="RESULTS"):
    fig, axes = plt.subplots(nrows=1, ncols=2, figsize=(17, 6))
    ax0 = axes[0]
    ax1 = axes[1]
    
    data = np.loadtxt(os.path.join(result_dir, "call_analytic.dat"))
    x = data[:, 0]
    y = data[:, 1]
    err = data[:, 2]
    
    data1 = np.loadtxt(os.path.join(result_dir, "call_numerical.dat"))
    x1 = data1[:, 0]
    y1 = data1[:, 1]
    err1 = data1[:, 2]
    
    data2 = np.loadtxt(os.path.join(result_dir, "put_analytic.dat"))
    x2 = data2[:, 0]
    y2 = data2[:, 1]
    err2 = data2[:, 2]
    
    data3 = np.loadtxt(os.path.join(result_dir, "put_numerical.dat"))
    x3 = data3[:, 0]
    y3 = data3[:, 1]
    err3 = data3[:, 2]
    
    ax0.errorbar(x, y, yerr=err, fmt='.', label='Analytic', color='navy')
    ax0.errorbar(x1, y1, yerr=err1, fmt='.', label='Numerical', color='red')
    ax0.grid(True, linestyle='--', alpha=0.7)
    ax0.axhline(y=y[-1], color='green', linestyle='-', label='Last Value Analytic')
    ax0.axhline(y=y1[-1], color='forestgreen', linestyle='-', label='Last Value Numerical')
    ax0.set_xlabel('N (Blocks)')
    ax0.set_ylabel("CALL[S(0), 0]")
    ax0.set_title("Call Option Comparison", fontsize="20", fontstyle='italic')
    ax0.legend()
    
    ax1.errorbar(x2, y2, yerr=err2, fmt='.', label='Analytic', color='navy')
    ax1.errorbar(x3, y3, yerr=err3, fmt='.', label='Numerical', color='red')
    ax1.grid(True, linestyle='--', alpha=0.7)
    ax1.axhline(y=y2[-1], color='green', linestyle='-', label='Last Value Analytic')
    ax1.axhline(y=y3[-1], color='forestgreen', linestyle='-', label='Last Value Numerical')
    ax1.set_xlabel('N (Blocks)')
    ax1.set_ylabel("PUT[S(0), 0]")
    ax1.set_title("Put Option Comparison", fontsize="20", fontstyle='italic')
    ax1.legend()
    
    plt.tight_layout()
    plt.show()


from scipy.special import erf
from numpy import exp
from numpy.lib.scimath import log, sqrt

S0 = 100.
K = 100.
T = 1.
r = 0.1
sigma = 0.25
t=0

def N(x):
    return 0.5 * (1. + erf(x / sqrt(2.)))

def black_scholes(S0, K, T, r, sigma):
    d1 = 1./(sigma * sqrt(T)) * (log(S0 / K) + (r + (sigma**2) / 2.) * T)
    d2 = d1 - sigma * sqrt(T)
    C = S0 * N(d1) - K * exp(-r * T) * N(d2)
    P = S0 *(N(d1) - 1.) - K * exp(-r * T) * (N(d2)-1.)
    return C, P




    
   