import streamlit as st
from streamlit_option_menu import option_menu
import seaborn as sns
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

st.set_page_config(page_title="Performance Predictor",layout="wide")

st.markdown("""
    <style>
        * {
            text-align: center !important;
        }
    </style>
""", unsafe_allow_html=True)

st.title("Performance Predictor")
st.header("Predicts student grades, exam results (Pass/Fail) using data. It identifies PIP students, analyzes problem areas, suggests personalized improvement actions.")
uploaded_file = st.file_uploader("Upload Student Data (CSV File)",type="csv")

selected = option_menu(
    menu_title=None,
    options=["Performance & PIP Analysis","Student Data Insights","Predict For New Student","Model Evaluation"],
    menu_icon="cast",
    default_index=0,
    orientation="horizontal",
)

data = pd.read_csv("trainingdata.csv")
df = pd.DataFrame(data)
tb = pd.DataFrame(data)

features = ["Attendance","Prev_Sem_Score","Daily_Study_Hours","HW_Completion","Class_Participation"]
for col in features:
    df[col] = pd.to_numeric(df[col], errors="coerce")
    df[col].fillna(df[col].mean(numeric_only = True))

sc = StandardScaler()
df[features] = sc.fit_transform(df[features])
    
le = LabelEncoder()
df["Final_Grade"] = le.fit_transform(df["Final_Grade"])
    
X = df[features]
y = df["Final_Grade"]
XTrain, XTest, YTrain, YTest = train_test_split(X, y, test_size=0.2, random_state=42)
    
model = RandomForestClassifier(random_state=42)
model.fit(XTrain, YTrain)

pred = model.predict(XTest)

ac = accuracy_score(pred, YTest)
cr = classification_report(pred, YTest)
cm = confusion_matrix(pred, YTest)

pipstud2 = df[df["Final_Grade"]==3].copy()
pipstud2["Issues"] = ""
pipstud2["Actions"] = ""
for i,row in pipstud2.iterrows():
    issues = []
    actions = []

    if row["Attendance"]<-0.5:
        issues.append("Low attendance")
        actions.append("Attend extra classes or remedial lectures")
    if row["Daily_Study_Hours"]<-0.5:
        issues.append("Low Daily Study Hours")
        actions.append("Increase study hours to at least 2 hrs/day")
    if row["HW_Completion"]<-0.5:
        issues.append("Low Homework completion")
        actions.append("Improve Homework completion")
    if row["Class_Participation"]<-0.5:
        issues.append("Low class participation")
        actions.append("Improve class participation")

    pipstud2.at[i,"Issues"] = ", ".join(issues)
    pipstud2.at[i,"Actions"] = ", ".join(actions)

df["Final_Grade"] = le.inverse_transform(df["Final_Grade"])

if uploaded_file:

    newdata = pd.read_csv(uploaded_file)
    newdatadf = pd.DataFrame(newdata)

    newdatadf_scaled = sc.transform(newdatadf)
    newdatadf_scaled = pd.DataFrame(newdatadf_scaled,columns = features)

    x1 = newdatadf_scaled[features]
    predictions = model.predict(x1)

    newdatadf_scaled["Final_Grade"] = ""
    fg1 = pd.DataFrame(predictions)
    newdatadf_scaled["Final_Grade"] = fg1

    pipstud1 = newdatadf_scaled[newdatadf_scaled["Final_Grade"]==3].copy()
    pipstud1["Issues"] = ""
    pipstud1["Actions"] = ""
    for i,row in pipstud1.iterrows():
        issues = []
        actions = []

        if row["Attendance"]<-0.5:
            issues.append("Low attendance")
            actions.append("Attend extra classes or remedial lectures")
        if row["Daily_Study_Hours"]<-0.5:
            issues.append("Low Daily Study Hours")
            actions.append("Increase study hours to at least 2 hrs/day")
        if row["HW_Completion"]<-0.5:
            issues.append("Low Homework completion")
            actions.append("Improve Homework completion")
        if row["Class_Participation"]<-0.5:
            issues.append("Low class participation")
            actions.append("Improve class participation")

        pipstud1.at[i,"Issues"] = ", ".join(issues)
        pipstud1.at[i,"Actions"] = ", ".join(actions)

    newdatadf["Final_Grade"] = ""
    fg = pd.DataFrame(predictions)
    newdatadf["Final_Grade"] = fg

    newdatadf["Result"] = ""
    result = []

    for i,row in newdatadf.iterrows():
        if row["Final_Grade"] == 3:
            result.append("Fail")
        else:
            result.append("Pass")

    newdatadf["Result"] = result
    newdatadf["Final_Grade"] = le.inverse_transform(newdatadf["Final_Grade"])

    if selected == "Student Data Insights":

        st.header("Grade Count")

        dist_col1, dist_col2 = st.columns(2)
        with dist_col1:
            st.header("") 
            fig1, ax1 = plt.subplots()
            sns.countplot(x='Final_Grade', data=newdatadf, order=['A','B','C','PIP'], ax=ax1)
            st.pyplot(fig1)

        with dist_col2:
            fig2, ax2 = plt.subplots()
            grade_percent = newdatadf['Final_Grade'].value_counts(normalize=True).sort_index()
            ax2.pie(grade_percent, labels=grade_percent.index, autopct='%1.1f%%')
            st.pyplot(fig2)

        fig3, ax3 = plt.subplots()
        df.hist(figsize=(10,10),bins=40, ax=ax3)
        plt.tight_layout()
        st.pyplot(fig3)

    if selected == "Performance & PIP Analysis":

        st.header("Predictions")
        st.write("Final_Grade & Result Are Predicted")
        st.dataframe(newdatadf)

        st.header("Performance Improvement Plan (PIP) Students")
        st.write(f"**Number of PIP Students:** {len(pipstud1)}")
        st.dataframe(pipstud1[['Issues','Actions']])

else:
    if selected == "Student Data Insights":

        st.header("Grade Count")
        
        dist_col1, dist_col2 = st.columns(2)
        with dist_col1:
            st.header("") 
            fig1, ax1 = plt.subplots()
            sns.countplot(x='Final_Grade', data=df, order=['A','B','C','PIP'], ax=ax1)
            ax1.set_title("Grade Count")
            st.pyplot(fig1)

        with dist_col2:
            fig2, ax2 = plt.subplots()
            grade_percent = df['Final_Grade'].value_counts(normalize=True).sort_index()
            ax2.pie(grade_percent, labels=grade_percent.index, autopct='%1.1f%%')
            st.pyplot(fig2)

        fig3, ax3 = plt.subplots()
        df.hist(figsize=(10,10),bins=40, ax=ax3)
        plt.tight_layout()
        st.pyplot(fig3)
        

    if selected == "Performance & PIP Analysis":
        st.header("Data Used For Training")
        st.dataframe(tb)

        st.header("Performance Improvement Plan (PIP) Students")
        st.write(f"**Number of PIP Candidates:** {len(pipstud2)}")
        st.dataframe(pipstud2[['Issues','Actions']])

if selected == "Predict For New Student":
    st.header("Predict For New Student")
    with st.form("new_student_form"):
        att = st.slider("Attendance (%)", 0, 100, 75)
        prev = st.slider("Previous Semester Score", 0, 100, 70)
        study = st.slider("Daily Study Hours", 0.0, 10.0, 2.0)
        hw = st.slider("Homework Completion Rate (%)", 0, 100, 80)
        part = st.slider("Class Participation Score (1-10)", 1, 10, 6)
        submit = st.form_submit_button("Predict Result")
        if submit:
            new_input = np.array([[att, prev, study, hw, part]])
            new_scaled = sc.transform(new_input)
            pred = model.predict(new_scaled)
            pred_label = le.inverse_transform(pred)[0]
            st.write(f"**Predicted Grade:** {pred_label}")
            if pred_label == "PIP":
                st.write(f"**Predicted Result:** Fail")
                issues = []
                actions = []
                if new_scaled[0][0] < -0.5: issues.append("Low attendance")
                if new_scaled[0][2] < -0.5: issues.append("Low study hours")
                if new_scaled[0][3] < -0.5: issues.append("Low homework completion")
                if new_scaled[0][4] < -0.5: issues.append("Low class participation")
                st.write("**Identified Problem Areas:**", ', '.join(issues) if issues else "None")

                if "Low attendance" in issues:
                    actions.append("Attend extra/remedial classes")
                if "Low study hours" in issues:
                    actions.append("Increase study hours to ≥2/day")
                if "Low homework completion" in issues:
                    actions.append("Complete all homework")
                if "Low class participation" in issues:
                    actions.append("Participate more in class")
                st.write("**Suggested Actions:**",', '.join(actions) if actions else "None")
            else:
                st.write(f"**Predicted Result:** Pass")

if selected == "Model Evaluation":

    evalcol1, evalcol2 = st.columns(2)

    with evalcol1:
        st.header(f"Accuracy: {ac*100:.0f}%")
        st.header("Classification Report")
        st.code(cr)

    with evalcol2:
        fig3, ax3 = plt.subplots()
        st.header("Confusion Matrix")
        sns.heatmap(cm, annot=True, fmt='d', xticklabels=le.classes_, yticklabels=le.classes_, ax=ax3, cmap="Blues")
        plt.xlabel('Predicted')
        plt.ylabel('Actual')
        st.pyplot(fig3)