
import os
import json
import joblib
import numpy as np

def init():
    global model

    # Get the registered model directory
    model_dir = os.getenv("AZUREML_MODEL_DIR")

    # Locate the model file
    model_path = os.path.join(
        model_dir,
        "diabetes_model.pkl"
    )

    # Load the trained model
    model = joblib.load(model_path)

    print("Diabetes prediction model loaded successfully")


def run(raw_data):
    try:
        # Parse incoming JSON request
        data = json.loads(raw_data)

        # Extract input features
        input_data = np.array(data["data"])

        # Make prediction
        predictions = model.predict(input_data)

        return {
            "result": predictions.tolist()
        }

    except Exception as e:
        return {
            "error": str(e)
        }
