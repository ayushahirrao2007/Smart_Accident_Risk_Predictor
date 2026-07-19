import joblib
import pandas as pd

# Load the preprocessor and model
preprocessor = joblib.load("models/preprocessor.pkl")
model = joblib.load("models/decision_tree.pkl")


def predict_accident(data):
    """
    Predict accident severity.

    Parameters:
    -----------
    data : dict
        Dictionary containing the input features.

    Returns:
    --------
    prediction : float
        Predicted value.
    """

    # Convert dictionary to DataFrame
    df = pd.DataFrame([data])

    # Preprocess the data
    transformed_data = preprocessor.transform(df)

    # Make prediction
    prediction = model.predict(transformed_data)

    return prediction[0]