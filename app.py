import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from scipy.stats import (
    norm,
    expon,
    gamma,
    weibull_min,
    lognorm
)

from src.distribution_analysis import analyze_distribution


st.set_page_config(
    page_title="Statistical Distribution Fitting Analyzer",
    layout="wide"
)

st.title("📊 Statistical Distribution Fitting Analyzer")

uploaded_file = st.file_uploader(
    "Upload CSV File",
    type="csv"
)

if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

    st.subheader("Dataset Preview")

    st.dataframe(df.head())

    numeric_columns = df.select_dtypes(include=np.number).columns

    feature = st.selectbox(
        "Select Numeric Column",
        numeric_columns
    )

    if st.button("Analyze Distribution"):

        result = analyze_distribution(df, feature)

        comparison = result["comparison"]
        data = result["data"]

        normal_params = result["normal_params"]
        exp_params = result["exp_params"]
        gamma_params = result["gamma_params"]
        weibull_params = result["weibull_params"]
        lognorm_params = result["lognorm_params"]

        st.success("Analysis Completed")

        # -----------------------------
        # Histogram + PDF
        # -----------------------------

        st.subheader("Histogram with Fitted Distributions")

        x = np.linspace(
            data.min(),
            data.max(),
            1000
        )

        fig, ax = plt.subplots(figsize=(10,6))

        ax.hist(
            data,
            bins=30,
            density=True,
            alpha=0.45,
            edgecolor="black",
            label="Histogram"
        )

        ax.plot(
            x,
            norm.pdf(x,*normal_params),
            label="Normal",
            linewidth=2
        )

        ax.plot(
            x,
            expon.pdf(x,*exp_params),
            label="Exponential",
            linewidth=2
        )

        ax.plot(
            x,
            gamma.pdf(x,*gamma_params),
            label="Gamma",
            linewidth=2
        )

        ax.plot(
            x,
            weibull_min.pdf(x,*weibull_params),
            label="Weibull",
            linewidth=2
        )

        ax.plot(
            x,
            lognorm.pdf(x,*lognorm_params),
            label="LogNormal",
            linewidth=2
        )

        ax.set_xlabel(feature)
        ax.set_ylabel("Density")
        ax.legend()

        st.pyplot(fig)

        # -----------------------------
        # Comparison Table
        # -----------------------------

        st.subheader("Comparison Table")

        st.dataframe(comparison)

        # -----------------------------
        # Best Distribution
        # -----------------------------

        best = comparison.iloc[0]

        st.subheader("🏆 Best Distribution")

        st.success(best["Distribution"])

        col1, col2 = st.columns(2)

        with col1:

            st.metric(
                "AIC",
                round(best["AIC"],2)
            )

            st.metric(
                "BIC",
                round(best["BIC"],2)
            )

        with col2:

            st.metric(
                "KS Statistic",
                round(best["KS Statistic"],4)
            )

            st.metric(
                "KS p-value",
                round(best["KS p-value"],4)
            )

        # -----------------------------
        # Download
        # -----------------------------

        csv = comparison.to_csv(index=False).encode()

        st.download_button(
            "Download Results CSV",
            csv,
            "distribution_results.csv",
            "text/csv"
        )