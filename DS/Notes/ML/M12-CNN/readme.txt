CNN for Image Classification

Learning Objectives
    What is Image Classification
    Why CNN is used for it
    How CNN extracts features automatically
    Dataset->Training->Prediction

What is Image Classification
    Input: Image
    Output: Label

    Image
    Cat
    Dog
    Car
    Person

Why CNN for Image Classification
    Images have:
        pixels arranged in grid
        patterns (edges, textures, shapes)
        spatial relationship

    Normal ANN:
        flattens image
        loses spatial information
        too many parameters
    CNN:
        Detects edges
        Detects shapes
        Detects objects
        Fewer parameters

    Complete CNN Pipeline for Image Classification

    Image -> Convolution -> ReLU -> Pooling -> Convolution -> Pooling -> Flatten -> Dense Layer -> Output (Softmax/ Sigmoid)

Step 1: Convolution (Feature Extraction)
    A small filter (kernel) moves over image

    it detects :
        edges
        corners
        textures

        Output = Feature Map

Step 2: ReLU Activation
    Removes negative values

    ReLU(x) = max(0,x)

    Adds non-linearity

Step 3: Pooling
    Reduces image size

    Takes maximum value from small region

    Why ?
        Reduce computation
        Reduce overfitting
        Keep important features

Step 4: Flatten
    Convert 2D feature maps -> 1D vector

Step 5: Fully Connected Layer
    Like normal ANN learns final Classification boundaries

Step 6: Output Layer
    Binary Classification
        1 neuron + sigmoid

    Multi-class classification    [ cat, dog, car ]         
        N neurons + Softmax

    
We will use MNIST dataset (images of handwritten digits 0-9)


create project directory
open terminal in vscode

create virtual environment

pip install tensorflow matplotlib



model.py
import tensorflow as tf
from tensorflow.keras import dataset, layers, models
import matplotlib.pyplot as plt

(X_train, y_train), (X_test, y_test) = datasets.mnist.load_data()

# normalize pixel values 0 - 1 from 0 - 255
# why we do this ? it helps neural networks train faster
X_train = X_train / 255.0
X_test = X_test / 255.0
print(X_train)
print(X_test)

# Add channel dimension
X_train = X_train.reshape(-1,28,28,1)   -1 means automatically calculates batch size
X_test = X_test.reshape(-1,28,28,1)

# Build CNN model
model.add(layers.Conv2D(32,(3,3), activation='relu',input_shape=(28,28,1)))
'''
    32 → number of filters ? Scans image with 32 small filters.
    (3,3) → filter size
    relu → activation function
    input_shape → shape of one input image
'''

# reduces feature map size, it takes 2x2 region and reduces image size in each 2x2
model.add(layers.MaxPooling2D((2,2)))

# Second Convolution Layer - 3,3 filter size
model.add(layers.Conv2D(64, (3,3),activation='relu'))
model.add(layers.MaxPooling2D((2,2)))

model.add(layers.Flatten())

model.add(layers.Dense(64, activation='relu'))

# Output layer
model.add(layers.Dense(10, activation='softmax'))

# update weights efficiently
# it tracks accuracy during training
model.compile(
    optimizer = 'adam',
    loss = 'sparse_categorical_crossentropy',
    metrics=['accuracy']
)

history = model.fit(
    X_train,
    y_train,
    epochs=5,   # all dataset is used 5 times
    validation_data=(X_test,y_test)   # evaluates model on test set after each epoch
)                                     # history → contains loss & accuracy per epoch

test_loss, test_acc = model.evaluate(X_test, y_test)
print("Test accuracy: ",test_acc)