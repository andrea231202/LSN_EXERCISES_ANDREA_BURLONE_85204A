import numpy as np
import matplotlib.pyplot as plt
import os
import tensorflow as tf
import keras

from keras.models import Sequential
from keras.layers import Dense, Activation
from keras import backend as K
from keras.utils import get_custom_objects

#  -- plot validation
def plot_valid(results, axes):
    y_target = results[8]
    y_valid = results[6]
    x_valid = results[7]
    params = results[9]
    axes.plot(x_valid, y_target, label='target') 
    axes.set_title(f'Validation: N_train={params[0]}, noise={params[1]}, N_epochs={params[2]}')
    axes.scatter(x_valid, y_valid, color='r', label='validation data')
    axes.legend()
    axes.grid(True)


# -- plot history
def plot_history(results, axes):
    loss = results[2]
    v_loss = results[3]
    params = results[9]
    axes.plot(loss)
    axes.plot(v_loss)
    axes.set_title(f'Model loss: N_train={params[0]}, noise={params[1]}, N_epochs={params[2]}')
    axes.set_ylabel('Loss')
    axes.set_xlabel('Epoch')
    axes.legend(['Train', 'Test'], loc='best')
    axes.grid(True)

# -- plot verify 
def plot_verify(results, axes):
    x_predicted = results[4]
    y_predicted = results[5]
    x_valid = results[7]
    y_target = results[8] 
    params = results[9]
    axes.scatter(x_predicted, y_predicted, color='r', label='predicted')
    axes.plot(x_valid, y_target, label='target')
    axes.set_title(f'Verify: N_train={params[0]}, noise={params[1]}, N_epochs={params[2]}')
    axes.grid(True)
    axes.legend()
    
# -- plot for analysis, to find optimized value of parameters
def plot_analysis(index, results):
    x = np.zeros(len(results))
    y = np.zeros(len(results))
    if index == 1: 
        title = "Noise Analysis"
        xlabel = 'sigma'
    if index == 0: 
        title = "Trains Analysis"
        xlabel = 'N trains'
    if index == 2: 
        title = "Epochs Analysis"
        xlabel = 'N epochs'

    for i, esp in enumerate(results):
        x[i] = esp[9][index]
        y[i] = esp[0]

    plt.plot(x, y)
    plt.title(f'{title}')
    plt.ylabel('Loss')
    plt.xlabel(f'{xlabel}')
    plt.show()  





def plot_valid_2D(results, a, b, c, d, ax, extr1, extr2, extr3, extr4):

    x_valid = results[7]
    y_valid = results[6]
    params = results[9]

    x1 = np.linspace(extr1, extr2, 60)
    x2 = np.linspace(extr3, extr4, 60)

    X1, X2 = np.meshgrid(x1, x2)
    Y_target = a*np.sin(b*X1**2 + c*X2**2) + d

    ax.plot_surface(X1, X2, Y_target,
                    cmap='viridis', alpha=0.5)

    ax.scatter(x_valid[:,0],
               x_valid[:,1],
               y_valid,
               color='red',
               s=20,
               label='validation data')

    ax.set_title(f'Validation 3D: N_train={params[0]}, noise={params[1]}')
    ax.set_xlabel('x1')
    ax.set_ylabel('x2')
    ax.set_zlabel('y')
    ax.legend()


def plot_verify_2D(results, a, b, c, d, ax, extr1, extr2, extr3, extr4):

    model = results[10]

    x1 = np.linspace(extr1, extr2, 60)
    x2 = np.linspace(extr3, extr4, 60)

    X1, X2 = np.meshgrid(x1, x2)

    Y_target = a*np.sin(b*X1**2 + c*X2**2) + d

    X_grid = np.column_stack((X1.ravel(), X2.ravel()))
    Y_pred = model.predict(X_grid, verbose=0).reshape(X1.shape)

    ax.plot_surface(X1, X2, Y_target,
                    cmap='Blues', alpha=0.4)

    ax.plot_surface(X1, X2, Y_pred,
                    cmap='Reds', alpha=0.6)

    ax.set_title('Target vs Predizione NN')
    ax.set_xlabel('x1')
    ax.set_ylabel('x2')
    ax.set_zlabel('y')



# --> FIT 1D with 2 parameters
def initialize_training_1D_2P(N_train, sigma, m, b, extr1, extr2):
    np.random.seed(0)
    x_train = np.random.uniform(-1, 1, N_train) 
    x_valid = np.random.uniform(extr1, extr2, 50)
    x_valid.sort()
    y_target = m * x_valid + b 
    y_train = np.random.normal(m * x_train + b, sigma) 
    y_valid = np.random.normal(m * x_valid + b, sigma)
    params = [N_train, sigma]
    return x_train, y_train, x_valid, y_valid, y_target, params


def model_fit_1D_2P(N_epochs, x_train, y_train, x_valid, y_valid, y_target, size_b, params, extra, extrb):
    
    os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3' 
    os.environ['TF_ENABLE_ONEDNN_OPTS'] = '0'
    # -- composing model
    model = keras.Sequential() 
    model.add(Dense(1, input_shape=(1,))) 
   
    model.compile(optimizer='sgd', loss='mse', metrics=['mse'])

    history = model.fit(x=x_train, y=y_train, 
          batch_size=size_b, epochs=N_epochs,
          shuffle=True, 
          verbose = 0,
          validation_data=(x_valid, y_valid))
   
    model.get_weights()
   
    score = model.evaluate(x_valid, y_valid, batch_size=size_b, verbose=0)
 
    x_predicted = np.random.uniform(extra, extrb, 100)
    y_predicted = model.predict(x_predicted)

    params.append(N_epochs)

    return score[0], score[1], history.history['loss'], history.history['val_loss'], x_predicted, y_predicted, y_valid, x_valid, y_target, params


def run_1D_2P(sigma, train, epoch, m, b, size_b, extr1, extr2):
    data = initialize_training_1D_2P(train, sigma, m, b, extr1, extr2) 
    result = model_fit_1D_2P(epoch, data[0], data[1], data[2], data[3], data[4], size_b, data[5], extr1, extr2)
    fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(20, 6))
    plot_history(result, ax1)
    plot_valid(result, ax2)
    plot_verify(result, ax3)
    plt.tight_layout()
    plt.show()


    





# --> FIT 1D WITH 4 PARAMETERS
def initialize_training_1D_4P(N_train, sigma, a, b, c, d, extr1, extr2):
    np.random.seed(0)
    x_train = np.random.uniform(-1, 1, N_train) 
    x_valid = np.random.uniform(extr1, extr2, 50)
    x_valid.sort()
    y_target = a * x_valid*x_valid*x_valid + b*x_valid*x_valid + c*x_valid + d # ideal (target) linear function
    y_train = np.random.normal(a * x_train*x_train*x_train + b*x_train*x_train + c*x_train + d, sigma) # actual measures from which we want to guess regression parameters
    y_valid = np.random.normal(a * x_valid*x_valid*x_valid + b*x_valid*x_valid + c*x_valid + d, sigma)
    params = [N_train, sigma]
    return x_train, y_train, x_valid, y_valid, y_target, params


def model_fit_1D_4P(N_epochs, x_train, y_train, x_valid, y_valid, y_target, size_b, params, extra, extrb):
    if extra != -1 or extrb != 1: 
        activ_funct = 'relu'
    else: activ_funct = 'tanh'
    os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3' 
    os.environ['TF_ENABLE_ONEDNN_OPTS'] = '0'
    
    model = keras.Sequential() 
    model.add(Dense(32, activation= activ_funct, input_shape=(1,))) 
    model.add(Dense(16, activation= activ_funct))
    model.add(Dense(1))
    
    model.compile(optimizer='adam', loss='mse', metrics=['mse'])

    history = model.fit(x=x_train, y=y_train, 
          batch_size=size_b, epochs=N_epochs,
          shuffle=True, 
          verbose = 0,
          validation_data=(x_valid, y_valid))
   
    model.get_weights()
  
    score = model.evaluate(x_valid, y_valid, batch_size=size_b, verbose=0)
 
    x_predicted = np.random.uniform(extra, extrb, 100)
    y_predicted = model.predict(x_predicted)

    params.append(N_epochs)

    return score[0], score[1], history.history['loss'], history.history['val_loss'], x_predicted, y_predicted, y_valid, x_valid, y_target, params



def run_1D_4P(sigma, train, epoch, a, b, c, d, size_b, extr1, extr2):
    data = initialize_training_1D_4P(train, sigma, a, b, c, d, extr1, extr2) 
    results = model_fit_1D_4P(epoch, data[0], data[1], data[2], data[3], data[4], size_b, data[5], extr1, extr2)
    fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(20, 6))
    plot_history(results, ax1)
    plot_valid(results, ax2)
    plot_verify(results, ax3)






# --> FIT 2D WITH 4 PARAMETERS
import numpy as np
def initialize_training_2D_4P(N_train, sigma, a, b, c, d, extr1, extr2, extr3, extr4):
    np.random.seed(0)
    x1_train = np.random.uniform(-1.5, 1.5, N_train) 
    x2_train = np.random.uniform(-1.5, 1.5, N_train)
    x1_valid = np.random.uniform(extr1, extr2, 100)
    x2_valid = np.random.uniform(extr3, extr4, 100)
    y_target = a*np.sin(b*x1_valid*x1_valid + c*x2_valid*x2_valid) + d
    y_train = np.random.normal(a*np.sin(b*x1_train*x1_train + c*x2_train*x2_train) + d, sigma) # actual measures from which we want to guess regression parameters
    y_valid = np.random.normal(a*np.sin(b*x1_valid*x1_valid + c*x2_valid*x2_valid) + d, sigma)
    x_train = np.column_stack((x1_train, x2_train))
    x_valid = np.column_stack((x1_valid, x2_valid))
    params = [N_train, sigma]
    return x_train, y_train, x_valid, y_valid, y_target, params


def model_fit_2D_4P(N_epochs, x_train, y_train, x_valid, y_valid, y_target, size_b, params, extr1, extr2, extr3, extr4):

    os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3'
    os.environ['TF_ENABLE_ONEDNN_OPTS'] = '0'

    model = tf.keras.Sequential()
    model.add(Dense(64, activation='tanh', input_shape=(2,)))
    model.add(Dense(32, activation='tanh'))
    model.add(Dense(16, activation='tanh'))
    model.add(Dense(1))

    model.compile(optimizer='adam', loss='mse', metrics=['mse'])

    history = model.fit(x_train, y_train, batch_size=size_b, epochs=N_epochs, shuffle=True, verbose=0, validation_data=(x_valid, y_valid))

    score = model.evaluate(x_valid, y_valid, batch_size=size_b, verbose=0)

    params.append(N_epochs)

    results = [
        score[0],
        score[1],
        history.history['loss'],
        history.history['val_loss'],
        x_valid,
        model.predict(x_valid, verbose=0),
        y_valid,
        x_valid,
        y_target,
        params,
        model
    ]

    return results


def run_2D_4P(sigma, train, epoch, a, b, c, d, size_b, extr1, extr2, extr3, extr4):

    data = initialize_training_2D_4P(train, sigma, a, b, c, d, extr1, extr2, extr3, extr4)

    results = model_fit_2D_4P(
        epoch,
        data[0], data[1],
        data[2], data[3],
        data[4], size_b, data[5],
        extr1, extr2, extr3, extr4
    )

    fig = plt.figure(figsize=(20,6))

    ax1 = fig.add_subplot(131)
    ax2 = fig.add_subplot(132, projection='3d')
    ax3 = fig.add_subplot(133, projection='3d')

    plot_history(results, ax1)
    plot_valid_2D(results, a, b, c, d, ax2, extr1, extr2, extr3, extr4)
    plot_verify_2D(results, a, b, c, d, ax3, extr1, extr2, extr3, extr4)

    plt.tight_layout()
    plt.show()





### README
