import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="Delivery Dashboard", layout="wide")
st.title("🚚 Delivery & Orders Dashboard")

# Load and clean dataset
@st.cache_data
def load_clean_data():
    # Read CSV
    df = pd.read_csv('/content/mdJrRQ.csv')
    # Drop duplicates
    df.drop_duplicates(inplace=True)
    # Clean values & fill missing
    df['Delivery_Min'] = df['Delivery_Min'].fillna(df['Delivery_Min'].median())
    df['Order_Amount'] = pd.to_numeric(df['Order_Amount'], errors='coerce')
    df['Order_Amount'] = df['Order_Amount'].fillna(df['Order_Amount'].median())
    
    # String standardizations
    df["City"] = df["City"].str.strip().str.title()
    df["Time_Slot"] = df["Time_Slot"].str.strip()
    df["Status"] = df["Status"].str.strip()
    return df

try:
    df = load_clean_data()
    
    # Sidebar filters
    st.sidebar.header("Filters")
    selected_city = st.sidebar.multiselect("Select City", options=df["City"].unique(), default=df["City"].unique())
    selected_status = st.sidebar.multiselect("Select Status", options=df["Status"].unique(), default=df["Status"].unique())
    
    filtered_df = df[df["City"].isin(selected_city) & df["Status"].isin(selected_status)]
    
    # Top indicators
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Orders", len(filtered_df))
    col2.metric("Avg Delivery Time (Min)", f"{filtered_df['Delivery_Min'].mean():.2f}")
    col3.metric("Total Sales Amount", f"Rs. {filtered_df['Order_Amount'].sum():,.2f}")
    
    # Visualizations
    st.subheader("Graphs & Analytics")
    fig_col1, fig_col2 = st.columns(2)
    
    with fig_col1:
        st.write("### Delivery Time distribution by City")
        fig, ax = plt.subplots(figsize=(8, 5))
        sns.barplot(data=filtered_df, x="City", y="Delivery_Min", hue="City", palette="Set2", ax=ax, legend=False)
        ax.set_ylabel("Delivery Minutes")
        st.pyplot(fig)
        
    with fig_col2:
        st.write("### Delivery Time vs Order Amount")
        fig2, ax2 = plt.subplots(figsize=(8, 5))
        sns.scatterplot(data=filtered_df, x="Order_Amount", y="Delivery_Min", hue="Status", palette="Set1", ax=ax2)
        ax2.set_xlabel("Order Amount (Rs.)")
        ax2.set_ylabel("Delivery Minutes")
        st.pyplot(fig2)
        
    st.subheader("Fully Cleaned Data View")
    st.dataframe(filtered_df)
    
except Exception as e:
    st.error(f"Error processing dataset: {e}")
