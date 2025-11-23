import math

TRAINING_DATA = [
    (1000, 300),  # House 1
    (1500, 450),  # House 2
    (1200, 350),  # House 3
    (2000, 580),  # House 4
    (800, 240),   # House 5
]


def calculate_best_fit_line(data):
    """
    Manually calculates the slope (m) and intercept (b) for a simple linear regression.
    """
    n = len(data)
    if n == 0:
        return 0, 0

    # Separate X and Y 
    X = [item[0] for item in data]
    Y = [item[1] for item in data]
    
    mean_X = sum(X) / n
    mean_Y = sum(Y) / n
    
    numerator = sum((x - mean_X) * (y - mean_Y) for x, y in zip(X, Y))
    denominator = sum((x - mean_X)**2 for x in X)
    
    m = numerator / denominator if denominator != 0 else 0
    
    # Calculate Intercept (b)
    # b = mean_Y - m * mean_X
    b = mean_Y - m * mean_X
    
    return m, b



def predict_price(sq_footage, slope, intercept):
    """
    Uses the linear equation (Price = slope * Size + intercept) to predict the price.
    """
   
    predicted_price = (slope * sq_footage) + intercept
    return predicted_price

# 4. Main Execution and Output ---
if __name__=="__main__": 
    
    
    slope, intercept = calculate_best_fit_line(TRAINING_DATA)
    
    print("--- 1. Model Training Results ---")
    print(f"Calculated Slope (m): {slope:.3f}")
    print(f"Calculated Intercept (b): {intercept:.3f}")
    print(f"The prediction formula is: Price = {slope:.3f} * Size + {intercept:.3f}")
    print("-" * 40)
    
    # Test cases for prediction
    test_sizes = [1300, 2500, 950]

    print("--- 2. Price Prediction Results ---")
    for size in test_sizes:
        # Get prediction
        predicted_price_k = predict_price(size, slope, intercept)
        
        # Format output
        predicted_price_usd = predicted_price_k * 1000
        
        print(f"\nHouse Size: {size} sqft")
        print(f"Predicted Price (in $K): ${predicted_price_k:.2f}K")
        print(f"Predicted Price (Full): ${predicted_price_usd:,.0f}")

        print("Final price is given for all the size of houses")