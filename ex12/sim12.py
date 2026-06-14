import numpy as np
import matplotlib.pyplot as plt
import os
import tensorflow as tf
import keras

seed=0
np.random.seed(seed) # fix random seed for numpy
tf.random.set_seed(seed) # fix random seed for tensorflow


#loading data and reshaping
from keras.datasets import mnist # dataset di immagini di numeri 28x28
def initialize_data_DNN(img_rows, img_cols, num_classes):
    # the data, split between train and test sets
    (X_train, Y_train), (X_test, Y_test) = mnist.load_data()
    print('X_train shape:', X_train.shape)
    print('Y_train shape:', Y_train.shape)
    # reshape data
    X_train = X_train.reshape(X_train.shape[0], img_rows*img_cols)
    X_test = X_test.reshape(X_test.shape[0], img_rows*img_cols)
    # cast to floats
    X_train = X_train.astype('float32')
    X_test = X_test.astype('float32')
    # rescale data in interval [0,1]
    X_train /= 255 
    X_test /= 255
    # convert class vectors to binary class matrices
    Y_train = keras.utils.to_categorical(Y_train, num_classes)
    Y_test = keras.utils.to_categorical(Y_test, num_classes)
    print('####### Data loaded successfully!')
    print('X_train reshape:', X_train.shape)
    print('Y_train reshape:', Y_train.shape)
    return X_train, X_test, Y_train, Y_test


#creation of DNN
from keras.models import Sequential
from keras.layers import Dense, Dropout, Input
def create_DNN(img_rows, img_cols, num_classes):
    # instantiate model
    model = Sequential()
    # add a dense all-to-all relu layer
    model.add(Dense(400,input_shape=(img_rows*img_cols,), activation='relu'))
    # add a dense all-to-all relu layer
    model.add(Dense(100, activation='relu'))
    # apply dropout with rate 0.5
    model.add(Dropout(0.5))
    # soft-max layer
    model.add(Dense(num_classes, activation='softmax'))
    
    print('####### Model architecture created successfully!')
    
    return model


# compiling the model
from keras.optimizers import SGD, Adam, RMSprop, Adagrad, Adadelta, Adam, Adamax, Nadam
def compile_model(img_rows, img_cols, num_classes, opt):
    # create the model
    model=create_DNN(img_rows, img_cols, num_classes)
    # compile the model
    model.compile(loss=keras.losses.categorical_crossentropy,#because is a classification task
                  optimizer=opt,
                  metrics=['acc'])
    print('####### Model compiled successfully and ready to be trained .')
    return model


# training of DNN
def training_DNN(img_rows, img_cols, num_classes, opt, size_b, epochs, data, plot):
    model_DNN = compile_model(img_rows, img_cols, num_classes, opt)
    history = model_DNN.fit(data[0], data[2],
          batch_size=size_b,
          epochs=epochs,
          shuffle=True, 
          verbose=0,
          validation_data=(data[1], data[3]))
    score = model_DNN.evaluate(data[1], data[3], verbose=0)
    if plot == 1:
        _, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
        # summarize history for accuracy
        ax1.plot(history.history['acc'])
        ax1.plot(history.history['val_acc'])
        ax1.set_title(f'Model Accuracy ({opt})')
        ax1.set_ylabel('model accuracy')
        ax1.set_xlabel('epoch')
        ax1.legend(['train', 'test'], loc='best')
        ax1.grid(True, linestyle='--', alpha=0.5, linewidth=0.5)
        # summarize history for loss
        ax2.plot(history.history['loss'])
        ax2.plot(history.history['val_loss'])
        ax2.set_title(f'Model Loss ({opt})')
        ax2.set_ylabel('model loss')
        ax2.set_xlabel('epoch')
        ax2.legend(['train', 'test'], loc='best')
        ax2.grid(True, linestyle='--', alpha=0.5, linewidth=0.5)
        # show
        plt.tight_layout()
        plt.show()
    print("####### DNN trained")
    return score[0], score[1], model_DNN, history.history['acc'], history.history['val_acc'], history.history['loss'], history.history['val_loss']


# predictions
def test_prediction(img_rows, img_cols, data, model):
    predictions = model.predict(data[1])
    X_test = data[1].reshape(data[1].shape[0], img_rows, img_cols,1)
    plt.figure(figsize=(15, 15)) 
    for i in range(10):    
        ax = plt.subplot(2, 10, i + 1)    
        plt.imshow(X_test[i, :, :, 0], cmap='gray')    
        plt.title("Digit: {}\nPredicted:    {}".format(np.argmax(data[3][i]), np.argmax(predictions[i])))    
        plt.axis('off') 
    print("####### Prediction of data test: ")
    plt.show()


def DNN_train_prediction(img_rows, img_cols, num_classes, opt, size_b, epochs):
    data = initialize_data_DNN(img_rows, img_cols, num_classes)
    model = training_DNN(img_rows, img_cols, num_classes, opt, size_b, epochs, data, 1)
    test_prediction(img_rows, img_cols, data, model[2])
    return model





from keras.layers import Flatten, Conv2D, MaxPooling2D
def initialize_data_CNN(img_rows, img_cols, num_classes):
    # the data, split between train and test sets
    (X_train, Y_train), (X_test, Y_test) = mnist.load_data()
    if keras.backend.image_data_format() == 'channels_first':
        X_train = X_train.reshape(X_train.shape[0], 1, img_rows, img_cols)
        X_test = X_test.reshape(X_test.shape[0], 1, img_rows, img_cols)
        input_shape = (1, img_rows, img_cols)
    else:
        X_train = X_train.reshape(X_train.shape[0], img_rows, img_cols, 1)
        X_test = X_test.reshape(X_test.shape[0], img_rows, img_cols, 1)
        input_shape = (img_rows, img_cols, 1)
    X_train = X_train.astype('float32') / 255
    X_test = X_test.astype('float32') / 255
    Y_train = keras.utils.to_categorical(Y_train, num_classes)
    Y_test = keras.utils.to_categorical(Y_test, num_classes)
    print('####### Data loaded successfully!')
    print('X_train shape:', X_train.shape)
    print('Y_train shape:', Y_train.shape)
    print()
    print(X_train.shape[0], 'train samples')
    print(X_test.shape[0], 'test samples')
    return X_train, X_test, Y_train, Y_test, input_shape



def create_CNN(data, opt, num_classes):
    model = Sequential()
    model.add(Conv2D(10, kernel_size=(5, 5),
                     activation='relu',
                     input_shape=data[4]))
    # Reduce spatial part
    model.add(MaxPooling2D(pool_size=(2, 2)))
    # Layer with more filters to extract comple features
    model.add(Conv2D(16, kernel_size=(5, 5), activation='relu'))
    # Reduce spatial part
    model.add(MaxPooling2D(pool_size=(2, 2)))
    # Plan 2D matrix to be flat in 1D vector before Dense layer
    model.add(Flatten())
    # Fully-Connected Layer (Dense) 
    model.add(Dense(64, activation='relu'))
    # Dropout to regolarize and prevent overfitting
    model.add(Dropout(0.5))
    # Final layer with ten classes and activation softmax
    model.add(Dense(num_classes, activation='softmax'))
    # compile the model
    model.compile(loss=keras.losses.categorical_crossentropy,
                  optimizer=opt,
                  metrics=['acc'])
    print('####### Model architecture created successfully!')
    return model


def training_CNN( opt, size_b, epochs, data, plot, num_classes):
    model_CNN = create_CNN(data, opt, num_classes)
    history = model_CNN.fit(data[0], data[2],
            batch_size=size_b,
            epochs=epochs,
            verbose=0,
            validation_data=(data[1], data[3]))
    # evaluate model
    score = model_CNN.evaluate(data[1], data[3], verbose=0)
    if plot == 1:
        _, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
        # summarize history for accuracy
        ax1.plot(history.history['acc'])
        ax1.plot(history.history['val_acc'])
        ax1.set_title(f'Model Accuracy ({opt})')
        ax1.set_ylabel('model accuracy')
        ax1.set_xlabel('epoch')
        ax1.legend(['train', 'test'], loc='best')
        ax1.grid(True, linestyle='--', alpha=0.5, linewidth=0.5)
        # summarize history for loss
        ax2.plot(history.history['loss'])
        ax2.plot(history.history['val_loss'])
        ax2.set_title(f'Model Loss ({opt})')
        ax2.set_ylabel('model loss')
        ax2.set_xlabel('epoch')
        ax2.legend(['train', 'test'], loc='best')
        ax2.grid(True, linestyle='--', alpha=0.5, linewidth=0.5)
        # show
        plt.tight_layout()
        plt.show()
    print("####### CNN trained")
    return score[0], score[1], model_CNN, history.history['acc'], history.history['val_acc'], history.history['loss'], history.history['val_loss']


def CNN_train_prediction(img_rows, img_cols, num_classes, opt, size_b, epochs):
    data = initialize_data_CNN(img_rows, img_cols, num_classes)
    model = training_CNN(opt, size_b, epochs, data, 1, num_classes)
    test_prediction(img_rows, img_cols, data, model[2])
    return model