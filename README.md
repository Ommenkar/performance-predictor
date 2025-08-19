# Performance Predictor

A **Streamlit-based Machine Learning web app** to predict student grades, identify at-risk students (PIP candidates), analyze performance insights, and suggest personalized improvement actions.  

## Features

- **Performance & PIP Analysis**  
  - Predict **Final Grade** and **Pass/Fail** status.  
  - Identify students needing a **Performance Improvement Plan (PIP)**.  
  - Suggest specific actions for improvement (attendance, homework, study hours, participation).  

- **Student Data Insights**  
  - Visualize grade distributions using **count plots** and **pie charts**.  
  - Explore statistical summaries and data histograms.  

- **Predict for New Student**  
  - Input attendance, previous semester scores, study hours, homework completion rate, and class participation.  
  - Get predicted grade, pass/fail status, and improvement suggestions in real-time.  

- **Model Evaluation**  
  - View **accuracy**, **classification report**, and **confusion matrix**.  
  - Understand how well the ML model performs on unseen data.  

---

## Tech Stack

- **Frontend**: Streamlit  
- **Data Processing**: Pandas, NumPy, Scikit-learn  
- **Visualization**: Matplotlib, Seaborn  
- **Model**: Random Forest Classifier  

---

## Installation

1. **Clone this repository**  
   ```bash
   git clone https://github.com/Ommenkar/performance-predictor.git
   cd performance-predictor
   ```

2. **Create and activate virtual environment (optional but recommended)**  
   ```bash
   python -m venv venv
   source venv/bin/activate   # For Linux/Mac
   venv\Scripts\activate      # For Windows
   ```

3. **Install required dependencies**  
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the Streamlit app**  
   ```bash
   streamlit run app.py
   ```

---

## How It Works

1. Upload a **CSV file** containing student data with features:
   - Attendance (%)
   - Previous Semester Score
   - Daily Study Hours
   - Homework Completion Rate (%)
   - Class Participation Score (1–10)

2. The app:
   - **Standardizes** features using `StandardScaler`
   - **Encodes** target labels using `LabelEncoder`
   - **Trains** a Random Forest Classifier
   - **Predicts** grades and pass/fail outcomes
   - **Identifies problem areas** and recommends corrective actions

---

## Example Output

- **Grade distribution charts** (count plots, pie charts)  
- **Performance Improvement Plan (PIP)** table with suggested actions  
- **Predicted Grade & Result** for new student input  
- **Confusion Matrix & Accuracy Report**  

---

## Project Structure

```
.
├── app.py                  # Main Streamlit app
├── trainingdata.csv       # Sample training dataset
├── predictgrades.csv       # Sample dataset for predicting grades
├── requirements.txt        # Python dependencies
└── README.md               # Project documentation
```

---

## Future Enhancements

- Add **multiple ML models** and allow user to choose  
- Deploy app on **Streamlit Cloud / Heroku / AWS**  
- Add **automated dataset validation** before upload  
- Generate **PDF reports** of predictions and insights  

---

## Author

**Om Menkar**  
- GitHub: [@Ommenkar](https://github.com/Ommenkar)  
- LinkedIn: [Om Menkar](https://www.linkedin.com/in/om-menkar-741204275/)  
