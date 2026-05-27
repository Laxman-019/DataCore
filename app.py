import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
# pip install matplotlib

# Function for Loading Dataset
def load_dataset(uploaded_file):
    if uploaded_file is not None:
        if uploaded_file.name.endswith(".csv"):
            df = pd.read_csv(uploaded_file)
        elif uploaded_file.name.endswith(".xlsx"):
            df = pd.read_excel(uploaded_file)
        else:
            raise ValueError("Unsupported File Format")
        return df

# Function for Shape of Dataset
def shape_of_dataset(df):
    st.subheader("Dataset Shape")
    rows, cols = df.shape
    col1, col2 = st.columns(2)

    col1.metric("Total Rows", rows)
    col2.metric("Total Columns", cols)
    return df.shape


# Function for Column Names
def column_names(df):
    st.subheader("Column Names")
    return df.columns

# Function for Unique Values of Columns
def unique_column_values(df):
    st.subheader("Unique Values of Selected Column")

    # Dropdown for Selecting Column
    selected_column = st.selectbox("Select Column",df.columns)
    
    # Unique Values
    unique_values = df[selected_column].unique()
    
    # Total Unique Values
    st.write(f"Total Unique Values : {len(unique_values)}")
    return unique_values

# Function for Missing Values
def missing_values(df):
    st.subheader("Missing Values")
    return df.isnull().sum()

# Function for Statistical Summary
def statistical_summary(df):
    st.subheader("Statistical Summary")
    return df.describe()

# Function for Missing Value Imputation
def missing_value_imputation(df):
    st.subheader("Missing Value Imputation")

    # Numerical Columns
    numerical_columns = df.select_dtypes(include=["int64", "float64"]).columns
    
    for column in numerical_columns:
        df[column] = df[column].fillna(df[column].median())
        
    # Categorical Columns
    categorical_columns = df.select_dtypes(include=["object"]).columns
    
    for column in categorical_columns:
        df[column] = df[column].fillna(df[column].mode()[0])
    return df

# Function for Missing Values After Imputation
def missing_values_after_imputation(df):
    st.subheader("Missing Values After Imputation")
    return df.isnull().sum()

# Function for Data Types
def check_data_types(df):
    st.subheader("Data Types")

    dtype_df = pd.DataFrame({
        "Column Name": df.columns,
        "Data Type": df.dtypes.astype(str)
    })

    return dtype_df

# Function for Categorical Columns
def categorical_columns(df):
    st.subheader("Categorical Columns")

    categorical_cols = df.select_dtypes(include=["object"]).columns

    return pd.DataFrame({
        "Categorical Columns": categorical_cols
    })

# Function for Numerical Columns
def numerical_columns(df):
    st.subheader("Numerical Columns")

    numerical_cols = df.select_dtypes(include=["int64", "float64"]).columns

    return pd.DataFrame({
        "Numerical Columns": numerical_cols
    })

# Function for Missing Values Percentage
def missing_values_percentage(df):

    missing_count = df.isnull().sum()

    missing_percentage = (missing_count / len(df)) * 100

    missing_df = pd.DataFrame({
        "Missing Values": missing_count,
        "Missing Percentage": missing_percentage
    })

    return missing_df

# Function for Missing Value Graph
def missing_value_graph(missing_df):
    st.subheader("Missing Values Percentage Graph")
    fig, ax = plt.subplots(figsize=(10,5))
    ax.bar(
        missing_df.index,
        missing_df["Missing Percentage"]
    )

    plt.xticks(rotation=45)

    ax.set_xlabel("Columns")
    ax.set_ylabel("Missing Percentage")
    ax.set_title("Missing Values Percentage")

    st.pyplot(fig)

# Streamlit Title
st.title("Accident Hotspot Analysis System")

# Sidebar
st.sidebar.title("Dashboard Menu")

# File Upload
uploaded_file = st.sidebar.file_uploader("Upload CSV or Excel File",type=["csv", "xlsx"])

# Check Uploaded File
if uploaded_file is not None:
    try:
        # Load Dataset
        df = load_dataset(uploaded_file)

        # Success Message
        st.success("Dataset Uploaded Successfully")

        # Shape of Dataset
        st.write(shape_of_dataset(df))

        # Dataset Preview
        st.subheader("Dataset Preview")
        st.dataframe(df)

        # Column Names
        st.write(column_names(df))

        # Unique Column Values Dropdown
        st.write(unique_column_values(df))

        # Check Data Type
        if st.button("Check Data Type"):
            st.table(check_data_types(df))

        # Dropdown Menu
        option = st.selectbox(
            "Select Option",
            (
                "None",
                "Categorical Columns",
                "Numeric Columns",
                "Check Missing Values"
            )
        )

        # Categorical Columns
        if option == "Categorical Columns":
            st.table(categorical_columns(df))

        # Numerical Columns
        if option == "Numeric Columns":
            st.table(numerical_columns(df))

        # Missing Values
        if option == "Check Missing Values":

            missing_df = missing_values_percentage(df)

            st.table(missing_df)

            missing_value_graph(missing_df)

        # Statistical Summary
        st.dataframe(statistical_summary(df))

        # Missing Value Imputation
        if st.button("Treat Missing Values"):

            df = missing_value_imputation(df)

            # Dataset After Imputation
            st.subheader("Dataset After Missing Value Imputation")
            st.dataframe(df)

            # Missing Values After Imputation
            st.dataframe(missing_values_after_imputation(df))

    except Exception as e:
        st.error(f"Error : {e}")

else:
    st.info("Please Upload Dataset")