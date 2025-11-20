# Interactive Data Analysis Notebook
# Data Scientist: 23f3000228@ds.study.iitm.ac.in

import marimo
__generated_with = "1.0"
app = marimo.App()

# Cell 1: Import libraries and setup
@app.cell
def __():
    import marimo as mo
    import numpy as np
    import pandas as pd
    import matplotlib.pyplot as plt
    import seaborn as sns
    from sklearn.datasets import make_regression
    return mo, np, pd, plt, sns, make_regression


# Cell 2: Generate synthetic dataset with variable dependencies
@app.cell
def __(make_regression, np, pd):
    # Generate synthetic data for analysis
    # This cell creates the base dataset that other cells will depend on
    X, y = make_regression(
        n_samples=200, 
        n_features=2, 
        noise=10, 
        random_state=42
    )
    
    # Create DataFrame for easier manipulation
    df = pd.DataFrame(X, columns=['Feature_A', 'Feature_B'])
    df['Target'] = y
    
    # Add some categorical variable for demonstration
    df['Category'] = np.where(df['Feature_A'] > 0, 'Group_1', 'Group_2')
    
    print("Dataset generated successfully!")
    print(f"Dataset shape: {df.shape}")
    return X, y, df


# Cell 3: Interactive slider widget for data sampling
@app.cell
def __(mo, df):
    # Interactive slider to control sample size
    # This widget's value will be used in subsequent cells
    sample_slider = mo.ui.slider(
        start=10, 
        stop=len(df),  # Depends on df from previous cell
        value=50, 
        step=5,
        label="Sample Size for Analysis:"
    )
    
    # Display the slider
    sample_slider
    return sample_slider,


# Cell 4: Dynamic analysis based on slider value
@app.cell
def __(df, sample_slider, pd, plt, sns):
    # This cell depends on both df and sample_slider
    # Demonstrates variable dependency between cells
    
    # Get the current sample size from the slider
    current_sample_size = sample_slider.value
    
    # Sample the data based on slider value
    sampled_df = df.sample(n=current_sample_size, random_state=42)
    
    # Calculate basic statistics
    stats = sampled_df[['Feature_A', 'Feature_B', 'Target']].describe()
    
    # Create visualization
    fig1, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4))
    
    # Scatter plot
    sns.scatterplot(data=sampled_df, x='Feature_A', y='Target', hue='Category', ax=ax1)
    ax1.set_title(f'Feature A vs Target (n={current_sample_size})')
    
    # Correlation heatmap
    correlation = sampled_df[['Feature_A', 'Feature_B', 'Target']].corr()
    sns.heatmap(correlation, annot=True, cmap='coolwarm', center=0, ax=ax2)
    ax2.set_title('Correlation Matrix')
    
    plt.tight_layout()
    
    # Return the sampled data and visualization
    return sampled_df, stats, fig1, current_sample_size


# Cell 5: Dynamic markdown output based on widget state
@app.cell
def __(mo, sampled_df, stats):
    # This cell dynamically updates based on the sampled_df from previous cell
    # Shows how markdown can reflect current widget state
    
    total_sample_size = len(sampled_df)
    mean_feature_a = stats.loc['mean', 'Feature_A']
    mean_feature_b = stats.loc['mean', 'Feature_B']
    
    markdown_output = mo.md(
        f"""
        # Interactive Data Analysis Report
        
        ## Current Analysis Configuration
        - **Sample Size**: {total_sample_size} observations
        - **Analyst**: 23f3000228@ds.study.iitm.ac.in
        - **Dataset Features**: 2 independent variables + 1 target
        
        ## Summary Statistics
        - Mean Feature A: {mean_feature_a:.2f}
        - Mean Feature B: {mean_feature_b:.2f}
        - Target Variable Range: {stats.loc['min', 'Target']:.1f} to {stats.loc['max', 'Target']:.1f}
        
        ## Data Flow Documentation
        1. **Cell 2** generates the base dataset
        2. **Cell 3** provides interactive sample size control
        3. **Cell 4** processes data based on slider value
        4. **Cell 5** (this cell) dynamically updates the report
        
        Adjust the slider above to see how the analysis changes with different sample sizes!
        """
    )
    
    markdown_output
    return markdown_output, total_sample_size, mean_feature_a, mean_feature_b


# Cell 6: Additional interactive analysis
@app.cell
def __(mo, sampled_df):
    # Another interactive element showing variable dependencies
    feature_selector = mo.ui.dropdown(
        options=['Feature_A', 'Feature_B'],
        value='Feature_A',
        label="Select Feature for Detailed Analysis:"
    )
    
    feature_selector
    return feature_selector,


# Cell 7: Feature-specific analysis
@app.cell
def __(feature_selector, plt, sampled_df, sns):
    # This cell depends on both the feature_selector and sampled_df
    selected_feature = feature_selector.value
    
    # Create feature-specific visualization
    fig2, (ax3, ax4) = plt.subplots(1, 2, figsize=(12, 4))
    
    # Distribution plot
    sns.histplot(data=sampled_df, x=selected_feature, hue='Category', ax=ax3)
    ax3.set_title(f'Distribution of {selected_feature}')
    
    # Box plot by category
    sns.boxplot(data=sampled_df, x='Category', y=selected_feature, ax=ax4)
    ax4.set_title(f'{selected_feature} by Category')
    
    plt.tight_layout()
    
    # Calculate feature statistics
    feature_stats = sampled_df[selected_feature].describe()
    
    return fig2, feature_stats, selected_feature


# Cell 8: Final summary with all dependencies
@app.cell
def __(mo, feature_stats, total_sample_size, selected_feature):
    # This cell shows dependencies from multiple previous cells
    final_summary = mo.md(
        f"""
        ## Analysis Complete! 🎉
        
        ### Final Summary
        - **Selected Feature**: {selected_feature}
        - **Sample Size**: {total_sample_size}
        - **Feature Statistics**:
          - Mean: {feature_stats['mean']:.2f}
          - Std: {feature_stats['std']:.2f}
          - Min: {feature_stats['min']:.2f}
          - Max: {feature_stats['max']:.2f}
        
        ### Notebook Features Demonstrated:
        ✅ Variable dependencies between cells  
        ✅ Interactive slider widget  
        ✅ Dynamic markdown output  
        ✅ Real-time analysis updates  
        ✅ Multiple widget interactions  
        
        *Notebook created by: 23f3000228@ds.study.iitm.ac.in*
        """
    )
    
    final_summary
    return final_summary,


if __name__ == "__main__":
    app.run()