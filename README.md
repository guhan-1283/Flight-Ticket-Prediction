# ✈️ Flight Price Prediction

A machine learning project that predicts domestic flight ticket prices in India using various regression models and a Streamlit web interface for real-time predictions.

---

## 📋 Table of Contents

- [Project Overview](#project-overview)
- [Dataset](#dataset)
- [Features](#features)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Usage](#usage)
- [Model Details](#model-details)
- [Technologies Used](#technologies-used)

---

## 🎯 Project Overview

This is an end-to-end machine learning project that predicts the price of airline tickets for domestic flights in India. The project includes:

- **Data Analysis & Preprocessing**: Exploratory data analysis and feature engineering
- **Model Training**: Multiple regression models with hyperparameter tuning
- **Interactive Web App**: Streamlit-based user interface for real-time price predictions
- **Model Serialization**: Trained models saved using pickle for production use

### Key Objective
To build a reliable model that accurately predicts flight ticket prices based on various flight parameters, enabling users to estimate ticket prices instantly.

---

## 📊 Dataset

**File**: `Flight_Price.csv`

The dataset contains information about flights and their corresponding ticket prices for Indian domestic routes.

### Dataset Characteristics:
- Multiple flight records with various attributes
- Target variable: Flight ticket price
- Features include flight details, timing information, and route information

---

## 🔍 Features

The model uses the following features for prediction:

### Categorical Features:
- **Airline**: Operating airline (Vistara, Air India, Indigo, GO FIRST, AirAsia, SpiceJet)
- **Source City**: Departure city (Delhi, Mumbai, Bangalore, Kolkata, Hyderabad, Chennai)
- **Destination City**: Arrival city (Mumbai, Delhi, Bangalore, Kolkata, Hyderabad, Chennai)
- **Departure Time**: When the flight departs (Morning, Early Morning, Evening, Night, Afternoon, Late Night)
- **Arrival Time**: When the flight arrives (Night, Evening, Morning, Afternoon, Early Morning, Late Night)
- **Class**: Travel class (Economy, Business)
- **Stops**: Number of stops (Zero, One, Two or More)

### Numerical Features:
- **Duration**: Flight duration in hours
- **Days Left**: Number of days until departure (booking advance)

---

## 📂 Project Structure

```
Flight Price Prediction/
├── README.md                 # Project documentation
├── app.py                    # Streamlit web application
├── Model.ipynb               # Jupyter notebook with model development
├── Flight_Price.csv          # Dataset
├── model.pkl                 # Trained model (serialized)
└── preprocess.pkl            # Preprocessing pipeline (serialized)
```

### File Descriptions:

**`Model.ipynb`**
- Data loading and exploration
- Exploratory Data Analysis (EDA)
- Data preprocessing and feature engineering
- Outlier detection and handling
- Model training with multiple algorithms
- Model evaluation and comparison
- Hyperparameter tuning using RandomizedSearchCV
- Model serialization

**`app.py`**
- Streamlit web interface
- User-friendly input for flight parameters
- Real-time price prediction
- Clean and intuitive UI with emojis and styling
- Displays predicted ticket price in Indian Rupees (₹)

---

## 💻 Installation

### Prerequisites:
- Python 3.7 or higher
- pip (Python package manager)

### Step 1: Clone or Download the Project
```bash
cd "Flight Price Prediction"
```

### Step 2: Install Required Libraries
```bash
pip install -r requirements.txt
```

Or manually install the required packages:
```bash
pip install pandas numpy scikit-learn streamlit
```

---

## 🚀 Usage

### Running the Streamlit Web App:

```bash
streamlit run app.py
```

The application will open in your default web browser at `http://localhost:8501`

### Using the Application:

1. **Select Flight Parameters**:
   - Choose your airline
   - Select source and destination cities
   - Pick departure and arrival times
   - Specify the class (Economy/Business)
   - Set number of stops
   - Enter flight duration in hours
   - Specify days left for travel

2. **Get Prediction**:
   - Click the "Predict Price 💰" button
   - View the estimated ticket price in Indian Rupees
   - See a summary of your selected route

### Running the Notebook:

Open `Model.ipynb` in Jupyter Notebook to:
- Explore the dataset and visualizations
- Understand the preprocessing steps
- Review model training and evaluation
- Experiment with different algorithms
- Modify and retrain models

---

## 🤖 Model Details

### Models Tested:
- Linear Regression
- Decision Tree Regressor
- Random Forest Regressor
- Gradient Boosting Regressor
- AdaBoost Regressor
- K-Neighbors Regressor
- Support Vector Regression (SVR)

### Best Model:
**Random Forest Regressor** was selected as the final model based on evaluation metrics and performance.

### Model Performance:
- The trained model is saved as `model.pkl`
- Preprocessing pipeline is saved as `preprocess.pkl`
- Both are loaded and used in `app.py` for predictions

### Key Preprocessing Steps:
- Categorical encoding using OneHotEncoder
- Numerical feature scaling using StandardScaler
- Outlier detection and removal using IQR method
- Train-test split for model evaluation

---

## 🛠️ Technologies Used

| Technology | Purpose |
|-----------|---------|
| **Python** | Programming language |
| **Pandas** | Data manipulation and analysis |
| **NumPy** | Numerical computing |
| **Scikit-learn** | Machine learning models and preprocessing |
| **Streamlit** | Web application framework |
| **Jupyter Notebook** | Interactive development environment |
| **Pickle** | Model serialization |

---

## 📈 Model Workflow

```
Data (Flight_Price.csv)
        ↓
   Preprocessing (Model.ipynb)
        ↓
   Feature Engineering
        ↓
   Model Training & Tuning
        ↓
   Model Evaluation
        ↓
Serialization (model.pkl, preprocess.pkl)
        ↓
Web Application (app.py)
        ↓
User Interface & Predictions
```

---

## 🎓 Learning Outcomes

This project demonstrates:
- End-to-end machine learning pipeline implementation
- Exploratory Data Analysis (EDA) techniques
- Data preprocessing and feature engineering
- Model selection and hyperparameter tuning
- Model evaluation and comparison
- Building interactive web applications with Streamlit
- Deploying ML models for real-world use

---

## 📝 Notes

- The model is trained on Indian domestic flight data
- Prices are predicted in Indian Rupees (₹)
- Model accuracy depends on the quality and representativeness of training data
- For production use, consider periodic retraining with updated data

---

## 👨‍💻 Author

This is an end-to-end ML project demonstrating practical machine learning implementation.

---

## 📄 License

This project is open source and available for educational purposes.

---

## 🤝 Contributing

Feel free to fork this project and submit improvements.

---

## 📧 Contact & Support

For questions or suggestions about this project, please refer to the notebook documentation and code comments.

---

*Last Updated: February 2026*
