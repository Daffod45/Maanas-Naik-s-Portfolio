import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import scipy.stats as sci
import numpy as np

st.title("The Maanasinator 3000")
st.text(
    "Welcome to the Maanasisnator 3000, My Statical Analysis App, Please manually enter your data "
    "or upload a CSV file. Note: Uploading a File will override any manually entered data."
)

# Section 1 : Data Entry
file_route, paper_route = st.tabs( ["Upload CSV File", "Enter CSV Data By Hand"])

with file_route:
    file_upload = st.file_uploader("Upload CSV File", type="csv")

    if file_upload is not None:
        try:
            file_data = pd.read_csv(file_upload)
        except Exception as e:
            st.write("Error Uploading File")
    else:
        pass

with paper_route:
    if "df" not in st.session_state:
        st.session_state["df"] = pd.DataFrame({
            "" : [""],
            "Frequency (Int Only)": [""]
        })

    df = st.session_state["df"]

    col_1_name = st.text_input(
        "Variable Name: (Note: Changing the Name will Reset Current Entries)",
        value = df.columns[0]
    )

    df.rename(columns={df.columns[0]: col_1_name,}, inplace=True)

    editable_df = st.data_editor(df, num_rows="dynamic")

    paper_data = editable_df

# Handling Which Data to Use

try:
    data = file_data
except Exception as e:
    data = paper_data

# Section 2 Data Visualization

# Data Distributions

options = [
    "None", "Norm Dist.", "Exponential Dist.", "Gamma Dist.","Beta Dist.",
    "Weibull Dist.", "Chi Squared Dist.", "Uniform Dist.", "Lognormal Dist.",
    "Pareto Dist.", "Triangle Dist."
]

selected_option = st.selectbox("Choose a Distribution:", options)

positive_blacklist = [
    "Expon. Dist.", "Gamma Dist.","Beta Dist.", "Weibull Dist.",
    "Chi Squared. Dist", "Lognormal Dist.", "Pareto Dist."
]

if selected_option in positive_blacklist:
    col1 = pd.to_numeric(data[data.columns[0]], errors='coerce')

    if (col1 < 0).any():
        st.error(
            "Warning: Selected Dist. is Not Compatible "
            "with Negative Values in Column 1"
        )
        st.stop()

if selected_option == "None":
    try:
        c_color = "#74014D"
        col1 = data.columns[0]
        col2 = data.columns[1]

        data[col1] = pd.to_numeric(data[col1], errors='coerce')
        data[col2] = pd.to_numeric(data[col2], errors='coerce')

        fig, ax = plt.subplots()
        ax.hist(
            data[col1],
            weights=data[col2],
            bins=len(data[col1].unique()),
            color = c_color
        )

        ax.set_title("Histogram")
        ax.set_xlabel(col1)
        ax.set_ylabel("Frequency")

        st.pyplot(fig)

    except Exception as e:
        if selected_option == "None":
            st.error("Error: Missing Manual Entries or File Upload")

#1 Norm Dist.

if selected_option == "Norm Dist.":

    try:

        c_color = "#74014D"
        col1 = data.columns[0]
        col2 = data.columns[1]

        data[col1] = pd.to_numeric(data[col1], errors='coerce')
        data[col2] = pd.to_numeric(data[col2], errors='coerce')

        fig, ax = plt.subplots()
        ax.hist(
            data[col1],
            weights=data[col2],
            bins=len(data[col1].unique()),
            density = True,
            color = c_color
        )

        ax.set_title("Histogram and Norm Dist.")
        ax.set_xlabel(col1)
        ax.set_ylabel("Frequency / PDF Density")

        raw_data = np.repeat(data[col1], data[col2])
        mu, sigma = sci.norm.fit(raw_data)

        manual_or_auto = ["Auto","Manual"]
        selected_par = st.selectbox(
            "Auto or Manual Parameters", manual_or_auto
        )

        if selected_par == "Auto":
            mu_slider = mu
            sigma_slider = sigma

        if selected_par == "Manual":
            mu_slider = st.slider(
                "Mean (μ)",
                min_value=float(np.min(raw_data)),
                max_value=float(np.max(raw_data)),
                value=float(mu),
                format = "%.6f"
            )

            sigma_slider = st.slider(
                "Standard Deviation (σ)",
                min_value=0.1,
                max_value=float(np.ptp(raw_data) * 2),
                value=float(sigma),
                format = "%.6f"
            )

        x = np.linspace(min(raw_data), max(raw_data), 200)
        y = sci.norm.pdf(x, loc=mu_slider, scale=sigma_slider)

        ax.plot(x, y, 'b-', lw=2, label="PDF", color = "black")
        ax.set_title("Histogram and Normal Dist.")
        st.pyplot(fig)

        data_col1 = data[col1].to_numpy()
        data_col2 = data[col2].to_numpy()

        hist_counts, bin_edges = np.histogram(raw_data, bins=len(np.unique(data[col1])), density = True)
        bin_widths = np.diff(bin_edges)
        pdf_empirical = hist_counts
        x_centers = bin_edges[:-1] + bin_widths / 2
        y_hist = sci.norm.pdf(x_centers, mu_slider, sigma_slider)

        mse = np.mean((pdf_empirical - y_hist) ** 2)
        rmse = np.sqrt(mse)
        mae = np.mean(np.abs(pdf_empirical - y_hist))

        error_table = pd.DataFrame(
            {
                "Mean Squared Error": [mse],
                "Root Mean Squared Error": [rmse],
                "Mean Absolute Error": [mae]
            }
        )

        st.table(error_table)

    except Exception as e:
        if selected_option == "Norm Dist.":
            st.error("Error: Missing Manual Entries or File Upload")

# 2 Exponential Distribution

if selected_option == "Exponential Dist.":

    try:
        c_color = "#74014D"
        col1 = data.columns[0]
        col2 = data.columns[1]

        data[col1] = pd.to_numeric(data[col1], errors='coerce')
        data[col2] = pd.to_numeric(data[col2], errors='coerce')

        fig, ax = plt.subplots()
        ax.hist(
            data[col1],
            weights=data[col2],
            bins=len(data[col1].unique()),
            density = True,
            color = c_color
        )

        ax.set_title("Histogram and Exponential Dist.")
        ax.set_xlabel(col1)
        ax.set_ylabel("Frequency / PDF Density")

        raw_data = np.repeat(data[col1], data[col2])
        loc_fit, scale_fit = sci.expon.fit(raw_data)

        manual_or_auto = ["Auto", "Manual"]
        selected_par = st.selectbox(
            "Auto or Manual Parameters", manual_or_auto
        )

        if selected_par == "Auto":
            loc_slider = loc_fit
            scale_slider = scale_fit

        if selected_par == "Manual":

            loc_slider = st.slider(
                "Location",
                min_value=float(np.min(raw_data)),
                max_value=float(np.max(raw_data)),
                value=float(loc_fit),
                format = "%.6f"
            )

            scale_slider = st.slider(
                "Scale",
                min_value=0.01,
                max_value=float(np.ptp(raw_data) * 2),
                value=float(scale_fit),
                format = "%.6f"
            )

        x = np.linspace(min(raw_data), max(raw_data), 200)
        y = sci.expon.pdf(x, loc=loc_slider, scale=scale_slider)

        ax.plot(x, y, 'r-', lw=2, label="Exponential PDF", color = "black")
        st.pyplot(fig)

        data_col1 = data[col1].to_numpy()
        data_col2 = data[col2].to_numpy()

        hist_counts, bin_edges = np.histogram(
            raw_data,
            bins=len(np.unique(data[col1])),
            density = True
        )

        bin_widths = np.diff(bin_edges)
        pdf_empirical = hist_counts
        x_centers = bin_edges[:-1] + bin_widths / 2

        y_hist = sci.expon.pdf(
            x_centers,
            loc=loc_slider,
            scale=scale_slider
        )

        mse = np.mean((pdf_empirical - y_hist) ** 2)
        rmse = np.sqrt(mse)
        mae = np.mean(np.abs(pdf_empirical - y_hist))

        error_table = pd.DataFrame(
            {
                "Mean Squared Error": [mse],
                "Root Mean Squared Error": [rmse],
                "Mean Absolute Error": [mae]
            }
        )

        st.table(error_table)

    except Exception as e:
        if selected_option == "Exponential Dist.":
            st.error("Error: Missing Manual Entries or File Upload")

if selected_option == "Gamma Dist.":

    try:
        c_color = "#74014D"
        col1 = data.columns[0]
        col2 = data.columns[1]

        data[col1] = pd.to_numeric(data[col1], errors='coerce')
        data[col2] = pd.to_numeric(data[col2], errors='coerce')

        fig, ax = plt.subplots()
        ax.hist(
            data[col1],
            weights=data[col2],
            bins=len(data[col1].unique()),
            density = True,
            color = c_color
        )

        ax.set_title("Histogram and Gamma Dist.")
        ax.set_xlabel(col1)
        ax.set_ylabel("Frequency / PDF Density")

        raw_data = np.repeat(data[col1], data[col2])
        a_fit, loc_fit, scale_fit = sci.gamma.fit(raw_data)

        manual_or_auto = ["Auto", "Manual"]
        selected_par = st.selectbox(
            "Auto or Manual Parameters", manual_or_auto
        )

        if selected_par == "Auto":
            loc_slider = loc_fit
            scale_slider = scale_fit
            a_slider = a_fit

        if selected_par == "Manual":
            loc_slider = st.slider(
                "Location",
                min_value=float(np.min(raw_data)),
                max_value=float(np.max(raw_data)),
                value=float(loc_fit),
                format = "%.6f"
            )

            scale_slider = st.slider(
                "Scale",
                min_value=0.01,
                max_value=float(np.ptp(raw_data) * 2),
                value=float(scale_fit),
                format = "%.6f"
            )

            a_slider = st.slider(
                "Shape",
                min_value = 0.1,
                max_value= float(a_fit*5),
                value = float(a_fit),
                format = "%.6f"
            )

        x = np.linspace(min(raw_data), max(raw_data), 200)
        y = sci.gamma.pdf(
            x,
            a=a_slider,
            loc=loc_slider,
            scale=scale_slider
        )

        ax.plot(x, y, 'r-', lw=2, label="Gamma PDF", color = "black")
        st.pyplot(fig)

        data_col1 = data[col1].to_numpy()
        data_col2 = data[col2].to_numpy()

        hist_counts, bin_edges = np.histogram(
            raw_data,
            bins=len(np.unique(data[col1])),
            density = True
        )

        bin_widths = np.diff(bin_edges)
        pdf_empirical = hist_counts
        x_centers = bin_edges[:-1] + bin_widths / 2

        y_hist = sci.gamma.pdf(
            x_centers,
            a_slider,
            loc=loc_slider,
            scale=scale_slider
        )

        mse = np.mean((pdf_empirical - y_hist) ** 2)
        rmse = np.sqrt(mse)
        mae = np.mean(np.abs(pdf_empirical - y_hist))

        error_table = pd.DataFrame(
            {
                "Mean Squared Error": [mse],
                "Root Mean Squared Error": [rmse],
                "Mean Absolute Error": [mae]
            }
        )

        st.table(error_table)

    except Exception as e:
        if selected_option == "Gamma Dist.":
            st.error("Error: Missing Manual Entries or File Upload")

if selected_option == "Weibull Dist.":

    try:
        c_color = "#74014D"
        col1 = data.columns[0]
        col2 = data.columns[1]

        data[col1] = pd.to_numeric(data[col1], errors='coerce')
        data[col2] = pd.to_numeric(data[col2], errors='coerce')

        fig, ax = plt.subplots()

        ax.hist(
            data[col1],
            weights=data[col2],
            bins=len(data[col1].unique()),
            density = True,
            color = c_color
        )

        ax.set_title("Histogram and Weibull Dist.")
        ax.set_xlabel(col1)
        ax.set_ylabel("Frequency / PDF Density")

        raw_data = np.repeat(data[col1], data[col2])
        c_fit, loc_fit, scale_fit = sci.weibull_min.fit(raw_data)

        manual_or_auto = ["Auto", "Manual"]
        selected_par = st.selectbox(
            "Auto or Manual Parameters", manual_or_auto
        )

        if selected_par == "Auto":
            loc_slider = loc_fit
            scale_slider = scale_fit
            c_slider = c_fit

        if selected_par == "Manual":
            loc_slider = st.slider(
                "Location",
                min_value=float(np.min(raw_data)),
                max_value=float(np.max(raw_data)),
                value=float(loc_fit)
            )

            scale_slider = st.slider(
                "Scale", min_value=0.01,
                max_value=float(np.ptp(raw_data) * 2),
                value=float(scale_fit)
            )

            c_slider = st.slider(
                "Shape C",
                min_value = 0.1,
                max_value= float(c_fit*5),
                value = float(c_fit)
            )

        x = np.linspace(min(raw_data), max(raw_data), 200)
        y = sci.weibull_min.pdf(
            x, c_slider,
            loc=loc_slider,
            scale=scale_slider
        )

        ax.plot(x, y, 'r-', lw=2, label="Beta PDF", color="black")
        st.pyplot(fig)

        data_col1 = data[col1].to_numpy()
        data_col2 = data[col2].to_numpy()

        hist_counts, bin_edges = np.histogram(
            raw_data,
            bins=len(np.unique(data[col1])),
            density = True
        )

        bin_widths = np.diff(bin_edges)
        pdf_empirical = hist_counts
        x_centers = bin_edges[:-1] + bin_widths / 2

        y_hist = sci.weibull_min.pdf(
            x_centers,
            c_slider,
            loc=loc_slider,
            scale=scale_slider
        )

        mse = np.mean((pdf_empirical - y_hist) ** 2)
        rmse = np.sqrt(mse)
        mae = np.mean(np.abs(pdf_empirical - y_hist))

        error_table = pd.DataFrame(
            {
                "Mean Squared Error": [mse],
                "Root Mean Squared Error": [rmse],
                "Mean Absolute Error": [mae]
            }
        )

        st.table(error_table)

    except Exception as e:
        if selected_option == "Weibull Dist.":
            st.error("Error: Missing Manual Entries or File Upload")

if selected_option == "Chi Squared Dist.":

    try:
        c_color = "#74014D"
        col1 = data.columns[0]
        col2 = data.columns[1]

        data[col1] = pd.to_numeric(data[col1], errors='coerce')
        data[col2] = pd.to_numeric(data[col2], errors='coerce')

        fig, ax = plt.subplots()
        ax.hist(
            data[col1],
            weights=data[col2],
            bins=len(data[col1].unique()),
            density = True,
            color = c_color
        )

        ax.set_title("Histogram and Chi Squared Dist.")
        ax.set_xlabel(col1)
        ax.set_ylabel("Frequency / PDF Density")

        raw_data = np.repeat(data[col1], data[col2])
        df_fit, loc_fit, scale_fit = sci.chi2.fit(raw_data)

        manual_or_auto = ["Auto", "Manual"]
        selected_par = st.selectbox(
            "Auto or Manual Parameters", manual_or_auto
        )

        if selected_par == "Auto":
            loc_slider = loc_fit
            scale_slider = scale_fit
            df_slider = df_fit

        if selected_par == "Manual":
            loc_slider = st.slider(
                "Location",
                min_value=float(np.min(raw_data)),
                max_value=float(np.max(raw_data)),
                value=float(loc_fit)
            )

            scale_slider = st.slider(
                "Scale",
                min_value=0.01,
                max_value=float(np.ptp(raw_data) * 2),
                value=float(scale_fit)
            )

            df_slider = st.slider(
                "Degrees of Freedom",
                min_value = 0.1,
                max_value= float(df_fit*5),
                value = float(df_fit)
            )

        x = np.linspace(min(raw_data), max(raw_data), 200)

        y = sci.chi2.pdf(
            x,
            df_slider,
            loc=loc_slider,
            scale=scale_slider
        )

        ax.plot(x, y, 'r-', lw=2, label="Chi Squared PDF", color = "black")
        st.pyplot(fig)

        data_col1 = data[col1].to_numpy()
        data_col2 = data[col2].to_numpy()

        hist_counts, bin_edges = np.histogram(
            raw_data,
            bins=len(np.unique(data[col1])),
            density = True
        )

        bin_widths = np.diff(bin_edges)
        pdf_empirical = hist_counts
        x_centers = bin_edges[:-1] + bin_widths / 2

        y_hist = sci.chi2.pdf(
            x_centers,
            df_slider,
            loc=loc_slider,
            scale=scale_slider
        )

        mse = np.mean((pdf_empirical - y_hist) ** 2)
        rmse = np.sqrt(mse)
        mae = np.mean(np.abs(pdf_empirical - y_hist))

        error_table = pd.DataFrame(
            {
                "Mean Squared Error": [mse],
                "Root Mean Squared Error": [rmse],
                "Mean Absolute Error": [mae]
            }
        )

        st.table(error_table)

    except Exception as e:
        if selected_option == "Chi Squared Dist.":
            st.error("Error: Missing Manual Entries or File Upload")

if selected_option == "Beta Dist.":

    try:
        c_color = "#74014D"
        col1 = data.columns[0]
        col2 = data.columns[1]

        data[col1] = pd.to_numeric(data[col1], errors='coerce')
        data[col2] = pd.to_numeric(data[col2], errors='coerce')

        fig, ax = plt.subplots()
        ax.hist(
            data[col1],
            weights=data[col2],
            bins=len(data[col1].unique()),
            density = True,
            color = c_color,
        )

        ax.set_title("Histogram and Beta Dist.")
        ax.set_xlabel(col1)
        ax.set_ylabel("Frequency / PDF Density")

        raw_data = np.repeat(data[col1], data[col2])
        a_fit, b_fit, loc_fit, scale_fit = sci.beta.fit(raw_data)

        manual_or_auto = ["Auto", "Manual"]
        selected_par = st.selectbox(
            "Auto or Manual Parameters", manual_or_auto
        )

        if selected_par == "Auto":
            loc_slider = loc_fit
            scale_slider = scale_fit
            a_slider = a_fit
            b_slider = b_fit

        if selected_par == "Manual":
            loc_slider = st.slider(
                "Location",
                min_value=float(np.min(raw_data)),
                max_value=float(np.max(raw_data)),
                value=float(loc_fit)
            )

            scale_slider = st.slider(
                "Scale",
                min_value=0.01,
                max_value=float(np.ptp(raw_data) * 2),
                value=float(scale_fit)
            )

            a_slider = st.slider(
                "Shape A",
                min_value = 0.1,
                max_value= float(a_fit*5),
                value = float(a_fit)
            )

            b_slider = st.slider(
                "Shape B",
                min_value=0.1,
                max_value=float(b_fit * 5),
                value=float(b_fit)
            )

        x = np.linspace(min(raw_data), max(raw_data), 200)

        y = sci.beta.pdf(
            x, a_slider,
            b_slider,
            loc=loc_slider,
            scale=scale_slider
        )

        ax.plot(x, y, 'r-', lw=2, label="Beta PDF", color = "black")
        st.pyplot(fig)

        data_col1 = data[col1].to_numpy()
        data_col2 = data[col2].to_numpy()

        hist_counts, bin_edges = np.histogram(
            raw_data,
            bins=len(np.unique(data[col1]))
            , density=True
        )

        bin_widths = np.diff(bin_edges)
        pdf_empirical = hist_counts
        x_centers = bin_edges[:-1] + bin_widths / 2

        y_hist = sci.beta.pdf(
            x_centers,
            a_slider,
            b_slider,
            loc=loc_slider,
            scale=scale_slider
        )

        mse = np.mean((pdf_empirical - y_hist) ** 2)
        rmse = np.sqrt(mse)
        mae = np.mean(np.abs(pdf_empirical - y_hist))

        error_table = pd.DataFrame(
            {
                "Mean Squared Error": [mse],
                "Root Mean Squared Error": [rmse],
                "Mean Absolute Error": [mae]
            }
        )

        st.table(error_table)

    except Exception as e:
        if selected_option == "Beta Dist.":
            st.error("Error: Missing Manual Entries or File Upload")

if selected_option == "Uniform Dist.":

    try:
        c_color = "#74014D"
        col1 = data.columns[0]
        col2 = data.columns[1]

        data[col1] = pd.to_numeric(data[col1], errors='coerce')
        data[col2] = pd.to_numeric(data[col2], errors='coerce')

        fig, ax = plt.subplots()
        ax.hist(
            data[col1],
            weights=data[col2],
            bins=len(data[col1].unique()),
            density = True,
            color = c_color
        )

        ax.set_title("Histogram and Uniform Dist.")
        ax.set_xlabel(col1)
        ax.set_ylabel("Frequency / PDF Density")

        raw_data = np.repeat(data[col1], data[col2])
        loc_fit, scale_fit = sci.uniform.fit(raw_data)

        manual_or_auto = ["Auto", "Manual"]
        selected_par = st.selectbox(
            "Auto or Manual Parameters", manual_or_auto
        )

        if selected_par == "Auto":
            loc_slider = loc_fit
            scale_slider = scale_fit

        if selected_par == "Manual":
            loc_slider = st.slider(
                "Location (Min)",
                min_value=float(np.min(raw_data)),
                max_value=float(np.max(raw_data)),
                value=float(loc_fit)
            )

            scale_slider = st.slider(
                "Scale (Max - Min)",
                min_value=0.01,
                max_value=float(np.ptp(raw_data) * 2),
                value=float(scale_fit))

        x = np.linspace(min(raw_data), max(raw_data), 200)

        y = sci.uniform.pdf(
            x,
            loc=loc_slider,
            scale=scale_slider
        )

        ax.plot(x, y, 'r-', lw=2, label="Uniform PDF", color = "black")
        st.pyplot(fig)

        data_col1 = data[col1].to_numpy()
        data_col2 = data[col2].to_numpy()

        hist_counts, bin_edges = np.histogram(
            raw_data,
            bins=len(np.unique(data[col1])),
            density=True
        )

        bin_widths = np.diff(bin_edges)
        pdf_empirical = hist_counts
        x_centers = bin_edges[:-1] + bin_widths / 2

        y_hist = sci.uniform.pdf(
            x_centers,
            loc=loc_slider,
            scale=scale_slider
        )

        mse = np.mean((pdf_empirical - y_hist) ** 2)
        rmse = np.sqrt(mse)
        mae = np.mean(np.abs(pdf_empirical - y_hist))

        error_table = pd.DataFrame(
            {
                "Mean Squared Error": [mse],
                "Root Mean Squared Error": [rmse],
                "Mean Absolute Error": [mae]
            }
        )

        st.table(error_table)

    except Exception as e:
        if selected_option == "Uniform Dist.":
            st.error("Error: Missing Manual Entries or File Upload")

if selected_option == "Lognormal Dist.":

    try:
        c_color = "#74014D"
        col1 = data.columns[0]
        col2 = data.columns[1]

        data[col1] = pd.to_numeric(data[col1], errors='coerce')
        data[col2] = pd.to_numeric(data[col2], errors='coerce')

        fig, ax = plt.subplots()
        ax.hist(
            data[col1],
            weights=data[col2],
            bins=len(data[col1].unique()),
            density = True,
            color = c_color
        )

        ax.set_title("Histogram and Lognormal Dist.")
        ax.set_xlabel(col1)
        ax.set_ylabel("Frequency / PDF Density")

        raw_data = np.repeat(data[col1], data[col2])
        s_fit, loc_fit, scale_fit = sci.lognorm.fit(raw_data)

        manual_or_auto = ["Auto", "Manual"]
        selected_par = st.selectbox(
            "Auto or Manual Parameters", manual_or_auto
        )

        if selected_par == "Auto":
            loc_slider = loc_fit
            scale_slider = scale_fit
            s_slider = s_fit

        if selected_par == "Manual":
            loc_slider = st.slider(
                "Location (Min)",
                min_value=float(np.min(raw_data)),
                max_value=float(np.max(raw_data)),
                value=float(loc_fit),
                format = "%.6f"
            )

            scale_slider = st.slider(
                "Scale (Max - Min)",
                min_value=0.01,
                max_value=float(np.ptp(raw_data) * 2),
                value=float(scale_fit),
                format = "%.6f"
            )

            s_slider = st.slider(
                "Shape (s)",
                min_value=0.01,
                max_value=float(s_fit * 5),
                value=float(s_fit),
                format = "%.6f"
            )

        x = np.linspace(min(raw_data), max(raw_data), 200)

        y = sci.lognorm.pdf(
            x,
            s=s_slider,
            loc=loc_slider,
            scale=scale_slider
        )

        ax.plot(x, y, 'r-', lw=2, label="Lognormal PDF", color = "black")
        st.pyplot(fig)

        data_col1 = data[col1].to_numpy()
        data_col2 = data[col2].to_numpy()

        hist_counts, bin_edges = np.histogram(
            raw_data,
            bins=len(np.unique(data[col1])),
            density=True
        )

        bin_widths = np.diff(bin_edges)
        pdf_empirical = hist_counts
        x_centers = bin_edges[:-1] + bin_widths / 2

        y_hist = sci.lognorm.pdf(
            x_centers,
            s_slider,
            loc=loc_slider,
            scale=scale_slider
        )

        mse = np.mean((pdf_empirical - y_hist) ** 2)
        rmse = np.sqrt(mse)
        mae = np.mean(np.abs(pdf_empirical - y_hist))

        error_table = pd.DataFrame(
            {
                "Mean Squared Error": [mse],
                "Root Mean Squared Error": [rmse],
                "Mean Absolute Error": [mae]
            }
        )

        st.table(error_table)

    except Exception as e:
        if selected_option == "Lognormal Dist.":
            st.error("Error: Missing Manual Entries or File Upload")

if selected_option == "Pareto Dist.":
    try:
        c_color = "#74014D"
        col1 = data.columns[0]
        col2 = data.columns[1]

        data[col1] = pd.to_numeric(data[col1], errors='coerce')
        data[col2] = pd.to_numeric(data[col2], errors='coerce')

        fig, ax = plt.subplots()
        ax.hist(
            data[col1],
            weights=data[col2],
            bins=len(data[col1].unique()),
            density = True,
            color = c_color
        )

        ax.set_title("Histogram and Pareto Dist.")
        ax.set_xlabel(col1)
        ax.set_ylabel("Frequency / PDF Density")

        raw_data = np.repeat(data[col1], data[col2])
        shape_fit, loc_fit, scale_fit = sci.pareto.fit(raw_data)

        manual_or_auto = ["Auto", "Manual"]
        selected_par = st.selectbox(
            "Auto or Manual Parameters", manual_or_auto
        )

        if selected_par == "Auto":
            loc_slider = loc_fit
            scale_slider = scale_fit
            shape_slider = shape_fit

        if selected_par == "Manual":
            loc_slider = st.slider(
                "Location (Min)",
                min_value=float(np.min(raw_data)),
                max_value=float(np.max(raw_data)),
                value=float(loc_fit)
            )

            scale_slider = st.slider(
                "Scale (Max - Min)",
                min_value=0.01,
                max_value=float(np.ptp(raw_data) * 2),
                value=float(scale_fit)
            )

            shape_slider = st.slider(
                "Shape (b)",
                min_value=0.01,
                max_value=float(shape_fit * 5),
                value=float(shape_fit)
            )

        x = np.linspace(min(raw_data), max(raw_data), 200)

        y = sci.pareto.pdf(
            x,
            shape_slider,
            loc=loc_slider,
            scale=scale_slider
        )

        ax.plot(x, y, 'r-', lw=2, label="Pareto PDF", color = "black")
        st.pyplot(fig)

        data_col1 = data[col1].to_numpy()
        data_col2 = data[col2].to_numpy()

        hist_counts, bin_edges = np.histogram(
            raw_data,
            bins=len(np.unique(data[col1])),
            density=True
        )

        bin_widths = np.diff(bin_edges)
        pdf_empirical = hist_counts
        x_centers = bin_edges[:-1] + bin_widths / 2

        y_hist = sci.pareto.pdf(
            x_centers,
            shape_slider,
            loc=loc_slider,
            scale=scale_slider
        )

        mse = np.mean((pdf_empirical - y_hist) ** 2)
        rmse = np.sqrt(mse)
        mae = np.mean(np.abs(pdf_empirical - y_hist))

        error_table = pd.DataFrame(
            {
                "Mean Squared Error": [mse],
                "Root Mean Squared Error": [rmse],
                "Mean Absolute Error": [mae]
            }
        )

        st.table(error_table)

    except Exception as e:

        if selected_option == "Pareto Dist.":

            st.error("Error: Missing Manual Entries or File Upload")

if selected_option == "Triangle Dist.":

    try:
        c_color = "#74014D"
        col1 = data.columns[0]
        col2 = data.columns[1]

        data[col1] = pd.to_numeric(data[col1], errors='coerce')
        data[col2] = pd.to_numeric(data[col2], errors='coerce')

        fig, ax = plt.subplots()
        ax.hist(
            data[col1],
            weights=data[col2],
            bins=len(data[col1].unique()),
            density = True,
            color = c_color
        )

        ax.set_title("Histogram and Triangle Dist.")
        ax.set_xlabel(col1)
        ax.set_ylabel("Frequency / PDF Density")

        raw_data = np.repeat(data[col1], data[col2])
        c_fit, loc_fit, scale_fit = sci.triang.fit(raw_data)

        manual_or_auto = ["Auto", "Manual"]
        selected_par = st.selectbox(
            "Auto or Manual Parameters", manual_or_auto
        )

        if selected_par == "Auto":
            loc_slider = loc_fit
            scale_slider = scale_fit
            c_slider = c_fit

        if selected_par == "Manual":
            loc_slider = st.slider(
                "Location (Min)",
                min_value=float(np.min(raw_data)),
                max_value=float(np.max(raw_data)),
                value=float(loc_fit)
            )

            scale_slider = st.slider(
                "Scale (Max - Min)",
                min_value=0.01,
                max_value=float(np.ptp(raw_data) * 2),
                value=float(scale_fit)
            )

            c_slider = st.slider(
                "Shape (c)",
                min_value=0.01,
                max_value=float(c_fit * 5),
                value=float(c_fit)
            )

        x = np.linspace(min(raw_data), max(raw_data), 200)

        y = sci.triang.pdf(
            x,
            c_slider,
            loc=loc_slider,
            scale=scale_slider
        )

        ax.plot(x, y, 'r-', lw=2, label="Triangle PDF", color = "black")
        st.pyplot(fig)

        data_col1 = data[col1].to_numpy()
        data_col2 = data[col2].to_numpy()

        hist_counts, bin_edges = np.histogram(
            raw_data,
            bins=len(np.unique(data[col1])),
            density=True
        )

        bin_widths = np.diff(bin_edges)
        pdf_empirical = hist_counts
        x_centers = bin_edges[:-1] + bin_widths / 2

        y_hist = sci.triang.pdf(
            x_centers,
            c_slider,
            loc=loc_slider,
            scale=scale_slider
        )

        mse = np.mean((pdf_empirical - y_hist) ** 2)
        rmse = np.sqrt(mse)
        mae = np.mean(np.abs(pdf_empirical - y_hist))

        error_table = pd.DataFrame(
            {
                "Mean Squared Error": [mse],
                "Root Mean Squared Error": [rmse],
                "Mean Absolute Error": [mae]
            }
        )

        st.table(error_table)

    except Exception as e:
        if selected_option == "Triangle Dist.":
            st.error("Error: Missing Manual Entries or File Upload")