Deep Learning - most important topics in modern AI

Deep Learning with TensorFlow & Keras - ANNs

Learning Objectives:
    What is DL
    What is ANN
    What is a neuron
    What are weights, bias, activation function
    How ANN learns
    How to build ANN using TensorFlow and Keras

What is Deep Learning?
    DL is subset of ML that uses Neural Networks with multiple layers to learn patterns.
    ML = Traditional models (Logistic, Decision Tree, SVM)
    DL = Neural networks (more powerful for complex data)

What is an Artificial Neural Network (ANN)?
    Brain has:
        neurons
        connections
        signals

    ANN has:
        Artificial neurons
        Weights
        Layers
    
Will a student pass or fail?
    Study hours
    attendance

    ANN:
        Take inputs - features [ 30, or many features ]
        Multiplies with weights
        Adds bias
        Passes through activation function
        Gives output - yes/no

Structure of ANN
    Input Layer
    Hidden Layer(s)
    Output layer

    Input Layer
        Takes features

        Example:
            Study Hours
            Attendance

            2 inputs → 2 neurons in input layer

    Hidden Layer
        Learning Happens
        Each neuron:
            output = (input*weight) + Bias  

        Then apply activation function


    Output Layer
        Final prediction
            1 neuron - Binary classification
            Multiple neurons - mutli-class classification

        1 neuron   Z = (X1 * W1) + (X2 * W2) + B
                   A = Activation(Z)

                   X = Input
                   W = Weight
                   B = Bias
                   A = Output

    Activation Functions
        ReLU    -   Hidden Layers
        Sigmoid -   Binary Output
        Softmax -   Multi-class

    ReLU(x) = max(0,x) 
    Removes negative values

How ANN Learns
    Forward Propagation
    Calculate Error (Loss Function)
    Backpropagation
    Update Weights

    Repeat until loss is minimized

Loss Function
    Measures how wrong the prediction is
    Binary classification
        Binary crossentropy


1. Install Libraries
    // tensorflow ? Deep learning framework
    // pandas ? Data handling 
    // Numpy ? Numerical operations
    // scikit-learn ? ML utilities 
    // matplotlib ? graph plotting

    pip install tensorflow pandas numpy scikit-learn matplotlib

    import pandas as pd
    import numpy as np
    from sklearn.model_selection import train_test_split  ? splits data into training and testing sets
        
    # scale normalize features [0 - 1] -  0 to 10 few values are 300 to 400
    # z = (value - mean) / std
    # this prevents large values (300 - 400 ) from dominating small ones

    from sklearn.preprocessing import StandardScaler
    

    # build ANN, layer by layer
    from tensorflow.keras.models import Sequential  ? builds model layer by layer

    # fully connected layer
    from tensorflow.keras.layers import Dense   ? full connected neural network layer
    import matplotlib.pyplot as plt  ? draw graphs

    data = {
            "StudyHours": [1,2,3,4,5,6,7,8,9,10],
            "Attendance": [40,45,50,60,65,70,75,80,85,90],
            "Pass": [0,0,0,0,1,1,1,1,1,1]
    }

    df = pd.DataFrame(data)

    # X = df.drop("Pass",axis=1)
    X = df[["StudyHours","Attendance"]]
    y = df["Pass"]

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    // 0 - 255  [ maximum values will be 0 to 100 ;  10% pixel will be in 100 to 255]
    // 0 - 1 [ 0.00134, 0.001244]
    //  z = (value - mean)  / std
    scaler = StandardScaler()
    X_train = scaler.fit_transform(X_train)  ? learn mean & std from training data
    X_test = scaler.transform(X_test)  ? apply same scaling to test data

    model = Sequential()  # creates empty ANN model

    # Dense connected layers, unit
    # first layer, 8 neurons, relu activation,   input_dim=2 ( SH, Attendance)
    model.add(Dense(units=8, activation="relu", input_dim=2)) # for hidden layers

    model.add(Dense(units=1, activation="sigmoid"))  # for output 


    model.compile(
        optimizer="adam",   # updates weights
        loss="binary_crossentropy",   # loss function for 0/1
        metrics=["accuracy"]  # performance metric
    )

    history = model.fit(
        X_train,
        y_train,
        epochs = 50,  # train for 50 iterations
        validation_data = (X_test, y_test)  # check validation accuracy after each epoch
    )

    # Tests performance
    loss, accuracy = model.evaluate(X_test, y_test)
    print("Accuracy:",accuracy)

    plt.plot(history.history["accuracy"],label="Train")
    plt.plot(history.history["val_accuracy"],label="validation")

    plt.legend()
    plt.show()





