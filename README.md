# House Price Prediction and Streamlit Demo App

## Project Overview
This project includes two Streamlit applications and a trained house price prediction model.

- `app.py`: A beginner Streamlit demo showcasing form widgets, tabs, and basic UI components.
- `housePredictionapp.py`: A house price prediction interface using a trained `RandomForest` model.
- `RF_model.joblib`: Saved prediction model used by the app.
- `cleaned_df.csv` and `with_location.csv`: Dataset files used for feature selection and location encoding.
- `Student_Performance.csv`: Sample dataset displayed in the demo app.

## Features
- Interactive Streamlit UI for data entry
- Location-based house price prediction
- Predicts price using inputs for:
  - location
  - square footage
  - number of bathrooms
  - BHK count
  - balcony count

## Files
- `app.py` - Streamlit demo app with input widgets and file upload support
- `housePredictionapp.py` - House prediction app using `RF_model.joblib`
- `RF_model.joblib` - Trained machine learning model
- `cleaned_df.csv` - Cleaned house data used for feature inputs
- `with_location.csv` - Location mapping and encoding data
- `Student_Performance.csv` - Dataset loaded in the demo app

## Setup
1. Activate your Python environment:
   ```bash
   myenv\Scripts\activate
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Run the Apps
- To run the demo app:
  ```bash
  streamlit run app.py
  ```
- To run the house price prediction app:
  ```bash
  streamlit run housePredictionapp.py
  ```

## Notes
- Ensure `RF_model.joblib`, `cleaned_df.csv`, and `with_location.csv` are in the project root.
- The predicted result is displayed in rupees as a formatted house price.
