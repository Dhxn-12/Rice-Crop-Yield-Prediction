# 🌾 Rice Crop Yield Prediction using Machine Learning

This project is a machine learning–based web application designed to predict
rice crop yield using satellite-derived vegetation indices and historical data.
The system helps farmers and agricultural planners make accurate and data-driven
decisions to improve agricultural productivity.

---

## 📌 Problem Statement
Traditional crop yield prediction methods rely on manual surveys and expert
estimation, which are:
- Time-consuming
- Costly
- Less accurate under changing environmental conditions

An automated and intelligent prediction system is required to improve accuracy
and efficiency.

---

## 💡 Proposed Solution
This project proposes a Machine Learning-based solution that:
- Uses NDVI and EVI values derived from satellite imagery
- Applies regression-based ML models to predict rice yield
- Provides a simple web interface using Flask
- Stores prediction history for reference

---

## 🧠 Machine Learning Model
- **Model Type:** Regression Model
- **Input Features:**
  - NDVI (Normalized Difference Vegetation Index)
  - EVI (Enhanced Vegetation Index)
  - Agricultural parameters
- **Output:** Predicted rice crop yield

The model is trained using historical satellite and crop data.

---

## 📊 Model Performance Evaluation
The performance of the machine learning model was evaluated using standard
regression metrics:

- **Accuracy:** Measures overall prediction correctness  
- **Precision:** Measures how close predicted values are to actual yield  
- **Recall:** Measures the model’s ability to predict actual yield values  
- **F1-Score:** Harmonic mean of precision and recall  

These metrics ensure that the model provides reliable and consistent predictions.

---

## 🛠️ Technologies Used
- **Programming Language:** Python
- **Web Framework:** Flask
- **Machine Learning:** Scikit-learn
- **Frontend:** HTML, CSS, JavaScript
- **Database:** SQLite
- **Libraries:** NumPy, Pandas, Rasterio

---

## 📂 Project Structure

Rice-Crop-Yield-Prediction/
│── app.py
│── train_model.py
│── ndvi_evi.py
│── create_history_table.py
│── init_db.py
│── final_satellite_dataset.csv
│── requirements.txt
│── templates/
│ ├── login.html
│ ├── signup.html
│ └── main.html
│── static/
│ ├── chart.min.js
│ └── spinner.gif
│── models/
│── README.md
│── .gitignore

---

## ▶️ How to Run the Project
1. Clone the repository:
git clone https://github.com/Dhxn-12/Rice-Crop-Yield-Prediction.git


2. Navigate to the project directory:
cd Rice-Crop-Yield-Prediction


3. Install required dependencies:
pip install -r requirements.txt


4. Run the application:
python app.py


5. Open browser and visit:
http://127.0.0.1:5000/

---

## 📊 Dataset Information
- Dataset includes satellite-derived vegetation indices and crop data
- File used: `final_satellite_dataset.csv`
- Large files and user-generated data are excluded for security and reproducibility

---

## 🔒 Security & Best Practices
- Database and uploaded files are excluded using `.gitignore`
- Model files are not stored to support retraining and reproducibility

---

## 🚀 Future Enhancements
- Weather API integration
- Support for multiple crops
- Deep learning-based prediction
- Cloud deployment

---

## 🎓 Academic Relevance
This project demonstrates:
- Application of Machine Learning in Agriculture
- Satellite data processing for yield prediction
- Integration of ML with web applications

---

Author
Dhanalakshmi
Rice Crop Yield Prediction Project
