import streamlit as st
import pandas as pd
import joblib
st.set_page_config(
    page_title="Placement AI",
    page_icon="🎓",  layout="wide"
)
model = joblib.load("placeai.pkl")
degree = joblib.load("degree.pkl")
department = joblib.load("department.pkl")
if "data" not in st.session_state:
    st.session_state.data = None
st.sidebar.image("https://tse4.mm.bing.net/th/id/OIP.vQqhM8hW3yPyBNzh1LfQhQHaBZ?r=0&rs=1&pid=ImgDetMain&o=7&rm=3",width=200)    
st.sidebar.title("🎓 Placement AI")
page = st.sidebar.selectbox(
    "Option",
  ["Home", "Prediction"])
if page == "Home":
    st.title("🎓 Student Placement Prediction AI")
    st.subheader("Welcome to Placement AI")
    st.write("""
    This application uses Machine Learning to predict
    student placement status based on academic performance.
    """)
    st.divider()
    st.header("🚀 Features")
    st.write("""
    - Excel Dataset Upload
    - Automatic Data Reading
    - Machine Learning Prediction
    - Placement Status Classification
    - Prediction Results
    """)
    st.divider()
    st.header("📂 Upload Student Dataset")
    st.info("""
📌 Required Columns
Your Excel file must contain the following columns:
- CGPA
- Aptitude_Score
- Projects
- Degree 
- Department""")
    file = st.file_uploader(
        "Choose Excel File",
        type=["xlsx"]
    )
    if file:
        df = pd.read_excel(file)
        st.session_state.data = df
        st.success("File Uploaded Successfully!")
        st.subheader("Uploaded Dataset")
        st.dataframe(df)
elif page == "Prediction":
   st.title("📊 Student Placement Prediction")
   st.subheader("Machine Learning Prediction")
   st.write("""
    Predict student placement status using
    CGPA, Aptitude Score and Projects.
    """)
   st.divider()

   try:
    if st.session_state.data is not None:
        df = st.session_state.data.copy()
        st.header("Uploaded Student Data")
        st.dataframe(df)
        df["Degree"] = degree.transform(df["Degree"])
        df["Department"] = department.transform(df["Department"])
        X = df[["CGPA", "Aptitude_Score", "Projects","Degree","Department"]]
        prediction = model.predict(X)
        result = []
        
        for i in prediction:
            if i == 1:
                result.append("Placed")
            else:
                result.append("Not Placed")
        df["Placement Status"] = result
        st.divider()
        st.header("🎯 Prediction Results")
        st.dataframe(df)
        st.divider()
        st.header("📈 Placement Summary")
        placed = result.count("Placed")
        not_placed = result.count("Not Placed")
        col1, col2, col3 = st.columns(3)
        col1.metric("Total Students", len(df))
        col2.metric("Placed", placed)
        col3.metric("Not Placed", not_placed)
        st.divider()
        st.download_button(
            "Download Prediction Result",
            df.to_csv(index=False),
            "placement_result.csv"
        )
    else:
        st.warning("Please upload an Excel file from the Home page first.")
   except Exception as e:
    st.error(f"Actual Error: {e}")    
st.divider()
st.write("Developed using Python, Pandas, Scikit-learn and Streamlit.")