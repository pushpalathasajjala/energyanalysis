import streamlit as st
import pandas as pd

# Set the title of the Streamlit app
st.title('Forecast Results Dashboard')

# Load the Excel file into a pandas DataFrame
df = pd.read_excel('forecast_results_2024_2029 (4).xlsx')

st.header('Original Data Overview')
# Display the original DataFrame
st.dataframe(df)

# Sidebar for filters
st.sidebar.header('Filter Options')

# Area Multi-select filter
selected_areas = st.sidebar.multiselect(
    'Select Area(s)',
    options=df['Area'].unique(),
    default=df['Area'].unique()
)

# Category Multi-select filter
selected_categories = st.sidebar.multiselect(
    'Select Category(s)',
    options=df['Category'].unique(),
    default=df['Category'].unique()
)

# Filter the DataFrame based on selections
filtered_df = df[
    df['Area'].isin(selected_areas) &
    df['Category'].isin(selected_categories)
]

st.header('Filtered Data')
# Display the filtered DataFrame
st.dataframe(filtered_df)

st.success('Dashboard code generated successfully. Save this as streamlit_dashboard.py')
