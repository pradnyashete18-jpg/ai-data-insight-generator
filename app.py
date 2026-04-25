import streamlit as st
import pandas as pd

st.set_page_config(page_title="AI Data Insight Generator", layout="centered")

# Title + Description
st.title(" AI Data Insight Generator")
st.write("Upload your dataset to explore insights, trends, and visualizations.")

uploaded_file = st.file_uploader("Upload CSV File", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)

    for col in df.columns:
        try:
            df[col] = pd.to_numeric(df[col])
        except:
            pass

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📄 Data Preview")
        st.dataframe(df)

    with col2:
        st.subheader("📊 Statistics")
        st.write(df.describe())

    st.divider()


    st.subheader("Visualization")

    numeric_cols = df.select_dtypes(include=['number']).columns

    if len(numeric_cols) > 0:
        selected_col = st.selectbox("Select column", numeric_cols)

        col3, col4 = st.columns(2)

        with col3:
            st.markdown("#### Line Chart")
            st.line_chart(df[selected_col])

        with col4:
            st.markdown("#### Bar Chart")
            st.bar_chart(df[selected_col])
    else:
        st.warning("No numeric columns available")

    st.divider()

    # Key Metrics
    st.subheader(" Key Metrics")

    if len(numeric_cols) > 0:
        metric_cols = st.columns(len(numeric_cols))

        for i, col in enumerate(numeric_cols):
            metric_cols[i].metric(
                label=f"{col} (Avg)",
                value=f"{df[col].mean():.2f}",
                delta=f"Max: {df[col].max()}"
            )
    else:
        st.warning("No numeric data available")

    st.divider()

    # Insights
    if st.button("🚀 Generate Insights"):
        with st.spinner("Analyzing data..."):

            st.subheader("🤖 Generated Insights")

            if len(numeric_cols) == 0:
                st.warning("No numeric data found.")
            else:
                insights = []

                for col in numeric_cols:
                    max_val = df[col].max()
                    min_val = df[col].min()
                    avg_val = df[col].mean()

                    insights.append(
                        f"🔹 {col} ranges between {min_val} and {max_val}, with an average of {avg_val:.2f}."
                    )

                    if len(df[col]) > 1:
                        if df[col].iloc[-1] > df[col].iloc[0]:
                            insights.append(f"📈 {col} shows an increasing trend.")
                        elif df[col].iloc[-1] < df[col].iloc[0]:
                            insights.append(f"📉 {col} shows a decreasing trend.")
                        else:
                            insights.append(f"⚖️ {col} is relatively stable.")

                for insight in insights:
                    st.write(insight)

                st.success("Insights generated successfully!")

else:
    st.info("Please upload a CSV file to begin.")