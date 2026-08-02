import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Input Plot Name
title = st.text_input("Enter Your Plot Title:", "Global Web Browser Market Share")

# File Upload CSV only
file = st.file_uploader("Upload a File", type="csv")

if file is not None:
    df = pd.read_csv(file)
    names = df.columns.tolist()  # ['Year', 'Google Chrome', 'Apple Safari', ...]
    col_names = np.array(df.columns)
    x = np.array(df[names[0]])  # Years axis array

    # 1. --- INTERACTIVE PREDICTION ENGINE ---
    st.markdown("---")
    st.subheader("🔮 Predictive Analytics Playground")
    
    col1, col2 = st.columns(2)
    with col1:
        # User chooses which browser to forecast
        browser_choices = names[1:]
        selected_browser = st.selectbox("Select Browser to Predict", browser_choices)
    
    with col2:
        # User inputs target year for forecasting
        max_year = int(x.max())
        target_year = st.number_input(
            "Enter Future Year to Predict", 
            min_value=max_year + 1, 
            max_value=2040, 
            value=max_year + 2
        )
    
    # Mathematical Modeling (Linear Regression using NumPy Polyfit)
    y_data = df[selected_browser].values
    model_coefficients = np.polyfit(x, y_data, 1) # Degree 1 = Straight line trajectory
    predict_function = np.poly1d(model_coefficients)
    
    # Calculate target output
    predicted_share = predict_function(target_year)
    # Clamp value so it cannot mathematically drop below 0% or above 100%
    predicted_share = max(0.0, min(100.0, predicted_share))
    
    # Display forecast cards 
    st.metric(
        label=f"Predicted {selected_browser} Share in {target_year}", 
        value=f"{predicted_share:.2f}%",
        delta=f"{(predicted_share - y_data[-1]):+.2f}% change from {max_year}"
    )
    st.markdown("---")

    # 2. --- RENDERING VISUALIZATIONS ---
    if st.button("Generate Trend Dashboard & Submit"):
        fig, ax = plt.subplots(figsize=(8, 5))
        
        # Pick 5 distinct colors matching reference style
        colors = ["#A1357A", "#B81D18", "#0B4FA4", "#3D7A25", "#E67E22"]
        tabs = st.tabs(names)

        for i, tab in enumerate(tabs):
            with tab:        
                st.header(f"{names[i]}")
                ax.clear()  # Clear canvas for a fresh drawing per tab
                ax.grid(axis='y', linestyle='-', linewidth=0.5, color='#E0E0E0', zorder=1)
                
                if names[i] != names[0]:
                    # --- INDIVIDUAL BROWSER TAB ---
                    st.write(df[[names[0], names[i]]])
                    
                    # Plot historical line
                    ax.plot(
                        x, df[names[i]], color=colors[i-1], linewidth=2.5,
                        marker='o', markersize=6, markerfacecolor='white',
                        markeredgecolor=colors[i-1], markeredgewidth=1.5, zorder=3,
                        label=f"Historical {names[i]}"
                    )
                    
                    # If the user is viewing the browser they just predicted, show it visually!
                    if names[i] == selected_browser:
                        # Draw extended predictive projection line
                        extended_x = np.append(x, target_year)
                        extended_y = predict_function(extended_x)
                        
                        ax.plot(
                            [x[-1], target_year], [y_data[-1], predicted_share], 
                            color=colors[i-1], linestyle="--", linewidth=2, zorder=2
                        )
                        ax.scatter(
                            target_year, predicted_share, color="#FF5722", 
                            s=80, marker='*', zorder=4, label=f"Prediction ({target_year})"
                        )
                    
                    ax.set_title(f"Trend Graph & Horizon Forecast for {names[i]}")
                    ax.set_ylabel("Market Share (%)")
                    ax.set_xlabel("Year")
                    ax.legend()
                    st.pyplot(fig)
                    
                else:
                    # --- 'YEAR' TAB (OVERVIEW PANEL) ---
                    st.write(df)
                    
                    # Loop through all browser columns 
                    for idx in range(1, len(names)):
                        ax.plot(
                            x, df[names[idx]], color=colors[idx-1], linewidth=2.5,
                            marker='o', markersize=6, markerfacecolor='white',
                            markeredgecolor=colors[idx-1], markeredgewidth=1.5, zorder=3,
                            label=names[idx]
                        )
                    
                    ax.set_title(title)
                    ax.set_xlabel("Year")
                    ax.set_ylabel("Market Share (%)")
                    ax.set_xticks(x)  
                    ax.legend(
                        loc="upper center", 
                        bbox_to_anchor=(0.5, -0.15),  
                        ncol=3,                       
                        frameon=True,                 
                        fancybox=False,               
                        edgecolor='#888888',          
                        fontsize=9                    
                    )
                    plt.tight_layout()
                    st.pyplot(fig)
else:
    st.info("💡 Please upload your historical browser share CSV file above to unlock calculations.")
