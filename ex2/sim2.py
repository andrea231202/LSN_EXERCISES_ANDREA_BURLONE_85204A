
import numpy as np
import os
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from scipy.optimize import curve_fit

## Base path
base_dir = "/home/andrea231202/magistrale/numerica/exercises/ex2"
result_dir = os.path.join(base_dir, "RESULTS")


def model(n, A):
    return A * np.sqrt(n)

import matplotlib.pyplot as plt
import numpy as np
import os
from scipy.optimize import curve_fit

def graph_data_blocking(filenames):
    if isinstance(filenames, str):
        filenames = [filenames]
    
    n = len(filenames)
    fig, axes = plt.subplots(1, n, figsize=(17 , 6), squeeze=False)
    
    for i, name in enumerate(filenames):
        ax = axes[0, i]
        data = np.loadtxt(os.path.join(result_dir, f"{name}.dat"))
        x, y, err = data[:, 0], data[:, 1], data[:, 2]
        last_value = y[-1]
        
        ylabel = "INTEGRAL" if "MC" in name else "RAY"
        
        ax.errorbar(x, y, yerr=err, fmt='.', label=f'{name}', alpha=1)

        
        if "rw_" in name:
            popt, _ = curve_fit(model, x, y, sigma=err);
            A_best = popt[0]
            ax.plot(x, model(x, *popt), color='red', label=f'Fit:  $A/\\sqrt{{N}}$ ($A$={A_best:.4f})')
            
            observed, expected, errors = y[2:], model(x[2:], *popt), err[2:]
            chi2 = np.sum(((observed - expected) / errors)**2)
            print(f"[{name}] chi2/ndof = {chi2 / (len(observed)-1):.4f}")
            if name == "rw_discrete": title = "RW Discrete"
            else: title = "RW Continuum"
        else:     
            ax.axhline(y=1, color='r', linestyle='--', label='True Value')
            ax.axhline(y=last_value, color='g', linestyle='-', label='Last Value')
        ax.set_title(title, fontsize="17", fontstyle='italic')
        ax.set_xlabel('n blocks')
        ax.set_ylabel(ylabel)
        ax.grid(True, linestyle='--', alpha=0.7)
        ax.legend()
        
    plt.tight_layout()
    plt.show()


def graph_data_blocking_Int(name):

    fig, axes = plt.subplots(1, 2, figsize=(17, 6))

    def fit_func(N, A):
        return A / np.sqrt(N)

    data = np.loadtxt(os.path.join(result_dir, f"{name}.dat"))
    x, y, err = data[:, 0], data[:, 1], data[:, 2]

    true_name = name.replace("_", " ")

    ax = axes[0]

    ax.errorbar(x, y, yerr=err, fmt='.', label=name)

    ax.axhline(y=1, color='r', linestyle='--', label='True Value: 1')
    ax.axhline(y=y[-1], color='g', linestyle='-', label=f'Last Value: {y[-1]:.4f}')

    ax.set_title(true_name, fontsize=20, fontstyle='italic')
    ax.set_xlabel('N (blocks)')
    ax.set_ylabel("INTEGRAL" if "MC" in name else "RAY")
    ax.grid(True, linestyle='--', alpha=0.7)
    ax.legend()

    ax = axes[1]

    ax.plot(x, err, '.', label='Progressive Error')

    mask = x > 1
    x_fit = x[mask]
    err_fit = err[mask]

    if len(x_fit) > 2:
        A0 = err_fit[-1] * np.sqrt(x_fit[-1])

        popt, _ = curve_fit(
            fit_func,
            x_fit,
            err_fit,
            p0=[A0],
            maxfev=10000
        )

        ax.plot(
            x_fit,
            fit_func(x_fit, *popt),
            'k--',
            label=r'Fit $A/\sqrt{N}$'
        )

    ax.set_title(true_name + " Error", fontsize=20, fontstyle='italic')
    ax.set_xlabel('N (blocks)')
    ax.set_ylabel('Error')
    ax.grid(True, linestyle='--', alpha=0.7)
    ax.legend()

    plt.tight_layout()
    plt.show()



def integral_comparison():
    data = np.loadtxt(os.path.join(result_dir, "MC_Unif.dat"))
    x = data[:, 0]
    y = data[:, 1]
    err = data[:, 2]
    data1 = np.loadtxt(os.path.join(result_dir, "MC_Non_Unif.dat"))
    x1 = data1[:, 0]
    y1 = data1[:, 1]
    err1 = data1[:, 2]
    plt.figure(figsize=(10, 7))
    plt.errorbar(x, y, yerr=err, fmt='.', label='Uniform', color='navy')
    plt.errorbar(x1, y1, yerr=err1, fmt='.', label='Importance Sampling', color='red')
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.axhline(y=y[-1], color='lightgreen', linestyle='-', label='Last Value Uniform')
    plt.axhline(y=y1[-1], color='forestgreen', linestyle='-', label='Last Value Importance Sampling')
    plt.xlabel('N (Blocks)')
    plt.ylabel("I")
    plt.title("Sampling Comparison", fontsize="17", fontstyle='italic')
    plt.legend()


def rw_comparison():
    data = np.loadtxt(os.path.join(result_dir, "rw_continuum.dat"))
    x = data[:, 0]
    y = data[:, 1]
    err = data[:, 2]

    data1 = np.loadtxt(os.path.join(result_dir, "rw_discrete.dat"))
    x1 = data1[:, 0]
    y1 = data1[:, 1]
    err1 = data1[:, 2]

    fig, axes = plt.subplots(1, 2, figsize=(17, 6))
    ax0 = axes[0]
    ax1 = axes[1]
    
    ax0.errorbar(x, y, yerr=err, fmt='.', label='Continuum', color='navy')
    ax0.errorbar(x1, y1, yerr=err1, fmt='.', label='Discrete', color='red')
    ax0.grid(True, linestyle='--', alpha=0.7)
    ax0.set_xlabel('N (Blocks)')
    ax0.set_ylabel("RW")
    ax0.set_title("RW Comparison", fontsize=17, fontstyle='italic')
    ax0.legend()

    def model(N, A):
        return A *np.sqrt(N)

    x_all = np.concatenate([x, x1])
    y_all = np.concatenate([y, y1])
    err_all = np.concatenate([err, err1])

    popt, _ = curve_fit(model, x_all, y_all, sigma=err_all, absolute_sigma=True)
    A_best = popt[0]

    true_cont = model(x, A_best)
    true_disc = model(x1, A_best)

    res = y - true_cont
    res1 = y1 - true_disc

    ax1.errorbar(x, res, yerr=err, fmt='-', label='Continuum', color='navy')
    ax1.errorbar(x1, res1, yerr=err1, fmt='-', label='Discrete', color='red')

    ax1.axhline(0, color='black', linestyle='--', alpha=0.6)
    ax1.grid(True, linestyle='--', alpha=0.7)
    ax1.set_xlabel('N (Blocks)')
    ax1.set_ylabel(r"$\Delta RW$")
    ax1.set_title("Difference: data - model", fontsize=17, fontstyle='italic')
    ax1.legend()

    plt.tight_layout()
    plt.show()


def trajectory(filenames):
    if isinstance(filenames, str):
        filenames = [filenames]
        
    n = len(filenames)
    fig = plt.figure(figsize=(7 * n, 7))
    
    for i, name in enumerate(filenames):
        ax = fig.add_subplot(1, n, i + 1, projection="3d")
        data = np.loadtxt(os.path.join(result_dir, f"trajectory_{name}.dat"))
        x, y, z = data[:, 0], data[:, 1], data[:, 2]
        
        ax.plot(x, y, z, label="Trajectory")
        ax.scatter(x[0], y[0], z[0], color="green", s=50, label="Starting point")
        ax.scatter(x[-1], y[-1], z[-1], color="red", s=50, label="Final point")
        
        max_range = np.array([np.ptp(x), np.ptp(y), np.ptp(z)]).max()
        mid = [np.mean(x), np.mean(y), np.mean(z)]
        ax.set_xlim(mid[0] - max_range/2, mid[0] + max_range/2)
        ax.set_ylim(mid[1] - max_range/2, mid[1] + max_range/2)
        ax.set_zlim(mid[2] - max_range/2, mid[2] + max_range/2)
        
        ax.set_title(f"Trajectory: {name}", fontsize="20", fontstyle='italic')
        ax.legend()
        
    plt.tight_layout()
    plt.show()



import numpy as np
import matplotlib.pyplot as plt

def plot_importance_sampling_comparison():

    x = np.linspace(0, 1, 100)
    
    f_x = (np.pi / 2) * np.cos((np.pi / 2) * x)
    p_x = 2 * (1 - x)
    
    plt.figure(figsize=(10, 6))

    plt.plot(x, f_x, label=r'$f(x) = \frac{\pi}{2} \cos(\frac{\pi}{2} x)$', color='blue', linewidth=2)
    plt.plot(x, p_x, label=r'$p(x) = 2(1-x)$', color='red', linestyle='--', linewidth=2)
    
    plt.fill_between(x, f_x, alpha=0.1, color='blue')
    
    plt.title('Comparison between importance samplinf function and integrand', fontsize="12", fontstyle='italic')
    plt.xlabel('x')
    plt.ylabel('y')
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.legend()
    plt.show()

