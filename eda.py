import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# EDA FUNCTION
def eda(df):
    st.title("Exploratory Data Analysis")

    # DATASET OVERVIEW
    st.subheader("Dataset Shape")
    col1, col2 = st.columns(2)

    col1.metric("Rows", df.shape[0])
    col2.metric("Columns", df.shape[1])

    st.subheader("Dataset Preview")

    st.dataframe(df.head())

    # DATA TYPES
    st.subheader("Data Types")

    dtype_df = pd.DataFrame({
        "Column": df.columns,
        "Data Type": df.dtypes.astype(str)
    })
    st.table(dtype_df)

    # MISSING VALUES
    st.subheader("Missing Values")
    missing_values = df.isnull().sum()
    missing_df = pd.DataFrame({
        "Column": missing_values.index,
        "Missing Values": missing_values.values
    })
    st.table(missing_df)

    # STATISTICAL SUMMARY
    st.subheader("Statistical Summary")

    st.dataframe(df.describe())

    # ACCIDENTS BY YEAR
    st.subheader("Accidents by Year")
    year_data = df.groupby("Year")["Total_Accidents"].sum()
    fig, ax = plt.subplots(figsize=(8,5))

    ax.plot(
        year_data.index,
        year_data.values,
        marker="o"
    )

    ax.set_xlabel("Year")
    ax.set_ylabel("Total Accidents")
    ax.set_title("Year Wise Accidents")

    st.pyplot(fig)

    # TOP STATES WITH ACCIDENTS
    st.subheader("Top States with Accidents")

    state_data = (
        df.groupby("State/UT")["Total_Accidents"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )

    fig, ax = plt.subplots(figsize=(10,5))

    ax.bar(
        state_data.index,
        state_data.values
    )

    plt.xticks(rotation=45)

    ax.set_xlabel("State")
    ax.set_ylabel("Accidents")
    ax.set_title("Top 10 States")

    st.pyplot(fig)

    # ROAD TYPE ANALYSIS
    st.subheader("Road Type Analysis")

    road_data = df["Road_Type"].value_counts()

    fig, ax = plt.subplots(figsize=(8,5))

    ax.pie(
        road_data.values,
        labels=road_data.index,
        autopct="%1.1f%%"
    )

    ax.set_title("Road Type Distribution")

    st.pyplot(fig)

    # VEHICLE TYPE ANALYSIS
    st.subheader("Vehicle Type Involved")

    vehicle_data = (
        df["Vehicle_Type_Involved"]
        .value_counts()
    )

    fig, ax = plt.subplots(figsize=(8,5))

    sns.barplot(
        x=vehicle_data.index,
        y=vehicle_data.values,
        ax=ax
    )

    plt.xticks(rotation=45)

    ax.set_xlabel("Vehicle Type")
    ax.set_ylabel("Count")
    ax.set_title("Vehicle Type Distribution")

    st.pyplot(fig)

    # ACCIDENT CAUSE ANALYSIS
    st.subheader("Accident Causes")

    cause_data = (
        df["Accident_Cause"]
        .value_counts()
    )

    fig, ax = plt.subplots(figsize=(8,5))

    sns.barplot(
        x=cause_data.index,
        y=cause_data.values,
        ax=ax
    )

    plt.xticks(rotation=45)

    ax.set_xlabel("Cause")
    ax.set_ylabel("Count")
    ax.set_title("Accident Causes")

    st.pyplot(fig)

    # CORRELATION HEATMAP
    st.subheader("Correlation Heatmap")

    numeric_df = df.select_dtypes(include=["int64", "float64"])

    fig, ax = plt.subplots(figsize=(10,6))

    sns.heatmap(
        numeric_df.corr(),
        annot=True,
        cmap="coolwarm",
        ax=ax
    )

    st.pyplot(fig)

    # PERSONS KILLED DISTRIBUTION
    st.subheader("Persons Killed Distribution")

    fig, ax = plt.subplots(figsize=(8,5))

    sns.histplot(
        df["Persons_Killed"],
        kde=True,
        ax=ax
    )

    ax.set_title("Persons Killed Distribution")

    st.pyplot(fig)

    # ACCIDENT TYPE ANALYSIS
    st.subheader("Accident Type Analysis")

    accident_type = (
        df["Accident_Type"]
        .value_counts()
    )

    fig, ax = plt.subplots(figsize=(8,5))

    sns.countplot(
        x=df["Accident_Type"],
        ax=ax
    )

    plt.xticks(rotation=45)

    ax.set_title("Accident Types")

    st.pyplot(fig)

    # EDA REPORT
    st.subheader("EDA Report")

    duplicate_rows = df.duplicated().sum()

    st.write(f"Total Duplicate Rows : {duplicate_rows}")

    st.write(
        f"Highest Accidents State : "
        f"{state_data.idxmax()}"
    )

    st.write(
        f"Most Common Road Type : "
        f"{road_data.idxmax()}"
    )

    st.write(
        f"Most Common Accident Cause : "
        f"{cause_data.idxmax()}"
    )

    st.success("EDA Completed Successfully")