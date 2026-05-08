Polynomial Regression

Learning Objectives
    Understsand non-linear relationships
    Learn Polynomial Features
    Compare Linear vs Polynomial Regression
    Visualize Underfitting vs Overfitting
    Build polynomial regression model
    Evaluate model using R² score


Till now, we worked with Linear Regression, where data follows a straight line.
But in real-world problems, data is often:  
    Curved
    Non-linear

Example:

    • Salary growth over time
    • Population growth
    • Sales trends

A straight line cannot fit such data.
    So we use: Polynomial Regression
    Companies use such models for better predictions.

Non-linear relationships
    Non-linear means data does not follow a straight line.
        y = x²

        Graph will be curved.
    
Polynomial Features
    We convert input into higher powers
        y = b0 + b1x + b2X² + b3x³    

    x², x³ help model curves
    More degree → more flexibility

Underfitting vs Overfitting
    Underfitting ?
        model too simple ( straight line for curve ) 
        High error

    Overfitting
        Model too complex (too many curves)
        Fits training data perfectly but fails on new data


Practical:

    import numpy as np
    import matplotlib.pyplot as plt
    from sklearn.linear_model import LinearRegression
    from sklearn.preprocessing import PolynomialFeatures
    from sklearn.metrics import r2_score

    np.random.seed(42)  // sets a fixed random seed

    X = np.sort(5 * np.random.rand(50, 1), axis=0)   // creates 50x1 array
    y = X**2 + np.random.randn(50,1)*2   // non linear data
    // X**2 square each value,  np.random.randn(50,1)*2  ? adds a random noise
    # Linear Regression
    lin_model = LinearRegression()
    lin_model.fit(X,y)   // Trains the model using input X and output y


    y_lin_pred = lin_model.predict(X)    // predicts output using the trained linear model

    poly = PolynomialFeatures(degree=2)  // creates polynomial features up to degree 2
                                // converts x into 1, x, x2

    X_poly = poly.fit_transform(X)      // transforms original data into polynomial form
                            // x = 3  becomes [1, 3, 9]
    poly_model = LinearRegression()
    poly_model.fit(X_poly, y)
    y_poly_pred = poly_model.predict(X_poly)

    print("Linear R²:", r2_score(y, y_lin_pred))  // higher value means better fit
    print("Polynomial R²:", r2_score(y, y_poly_pred))  // much higher for curved data

    plt.scatter(X, y, color="blue", label="Actual Data")
    // plots original data points as blue dots

    plt.plot(X,y_lin_pred, color="red", label="Linear")
    //Draws the linear regression line in red.

    plt.plot(X, y_poly_pred, color="green", label="Polynomial (deg=2)")
    // Draws the polynomial curve in green.

    plt.xlabel("X")  // Sets label for X-axis.
    plt.ylabel("y")     // Sets label for Y-axis

    plt.title("Linear vs Polynomial Regression")
    // Adds a chart title

    plt.legend()
    // Displays the legend.

    plt.show()
    // Renders the graph on screen.

Complete Flow
    Generate Data
        ↓
    Train Linear Model
        ↓
    Train Polynomial Model
        ↓
    Evaluate Both
        ↓
    Visualize Results

Expected Output
    Linear R²: 0.87
    Polynomial R²: 0.96

    Polynomial performs better because the data is curved.

Why Polynomial Wins?
    Linear Regression fits a straight line.
    Our data follows a parabola (y = x²).
    Polynomial Regression captures curvature.

Visual Interpretation
    Blue dots → Actual data
    Red line → Straight line (underfitting)
    Green curve → Better fit

Polynomial Regression is Linear Regression applied on transformed polynomial 
features. 
It helps model non-linear relationships while still using a linear algorithm


Polynomial Regression is used in:
    • Growth prediction
    • Demand forecasting
    • Trend analysis