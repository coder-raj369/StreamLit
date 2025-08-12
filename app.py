import streamlit as st
import pandas as pd
import pickle as pk

# Css
st.markdown("""
    <style>
    .main {
        background-color: #f4f4f8;
    }
    </style>
    """, unsafe_allow_html=True)

# Header
st.title('Salary Prediction App')

st.markdown(
    """
    Predict your yearly salary based on your profile.
    ---
    """
)

# Load model
load_model = pk.load(open('Salary_model.pickle', 'rb'))

# Input panel
with st.form("input_form"):
    st.header('Enter your details')
    col1, col2 = st.columns(2)
    age = col1.number_input("Age", min_value=20, max_value=60, value=25)
    expe = col2.number_input("Experience (years)", min_value=0, max_value=25, value=2)
    degree = st.selectbox("Education Level", ["Bachelor's", "Master's", "PhD"])
    submit = st.form_submit_button("Predict Salary")

# Degree encoding
degree_map = {
    "Bachelor's": (1, 0, 0),
    "Master's": (0, 1, 0),
    "PhD": (0, 0, 1)
}
b, m, p = degree_map[degree]

# Prediction
if submit:
    #summary card
    with st.expander("See your input summary"):
        st.info(
            f"Age: {age}\n\n"
            f"Experience: {expe} years\n\n"
            f"Degree:{degree}"
        )

    # DataFrame
    df = pd.DataFrame({
        'Age': [age],
        'Years of Experience': [expe],
        "Bachelor's": [b],
        "Master's": [m],
        'PhD': [p]
    })
    result = load_model.predict(df)[0]
    st.success(f"🎉 Estimated Salary: Rs.{result:,.2f}")
    st.caption("💡 *Note: This is an estimate. Actual offers may vary!")
