# Lab Assignment 7: Data Visualization with Matplotlib and Seaborn

**Course:** School of Computer Engineering and Technology  
**Assignment No:** 7  

## Problem Statement

Load the dataset and plot the data using line, bar, scatter plots, and heatmap with Seaborn and Matplotlib libraries.

## Aim

Write a Python program to load a dataset and visualize the data using line, bar, scatter, and heatmap plots with Matplotlib and Seaborn.

## Objectives

1. To understand the importance of data visualization in data analysis.
2. To load and explore a dataset using Pandas.
3. To create line, bar, and scatter plots using Matplotlib.
4. To create a heatmap using Seaborn for visualizing relationships among numerical variables.
5. To interpret patterns, trends, comparisons, and correlations from graphical representations.

## Theory

1. **What is data visualization and why is it important in data analysis?**
   * **Data Visualization Definition:** Data visualization is the graphical representation of information and data using visual elements like charts, graphs, and maps. It is important because it makes complex datasets easier to understand, quickly reveals hidden trends, patterns, and outliers, and supports effective data-driven decision-making.

2. **What is the difference between line, bar, and scatter plots?**
   * **Line Plot:** Displays information as a series of data points connected by straight line segments; best for showing trends or continuous changes over time or ordered intervals.
   * **Bar Plot:** Uses rectangular bars with lengths proportional to the values they represent; ideal for comparing discrete categories or groups.
   * **Scatter Plot:** Uses Cartesian coordinates to display values for two numerical variables as individual points; best for identifying relationships, clusters, and correlations between variables.

3. **What is a heatmap and how is it useful for representing correlation between numerical variables?**
   * **Heatmap Definition:** A heatmap is a 2-dimensional graphical representation of data where individual matrix values are represented as colors. In a correlation matrix, a heatmap uses color gradients and annotations to quickly highlight the strength and direction (positive, negative, or neutral) of linear relationships between pairs of numerical variables.

4. **What are Matplotlib and Seaborn?**
   * **Matplotlib:** A foundational, low-level Python plotting library that provides comprehensive control over figure elements to create static, animated, and interactive visualizations.
   * **Seaborn:** A high-level statistical data visualization library built on top of Matplotlib that integrates closely with Pandas DataFrames and provides attractive default themes and specialized plots like heatmaps.

## Platform

* **OS:** Windows / Ubuntu
* **Editor:** Python Editor (Jupyter Notebook, IDLE, or any IDE)

## Algorithm / Pseudo Code

1. **Start.**
2. **Import** the required libraries: `pandas`, `matplotlib.pyplot`, and `seaborn`.
3. **Load** the given dataset (`.csv` or `.xls`/`.xlsx`) using Pandas.
4. **Display and inspect** the dataset using suitable Pandas functions (`head()`, `info()`, `describe()`).
5. **Select** appropriate numerical and categorical columns for visualization.
6. **Plot** the selected data using a **line plot** (`plt.plot()`).
7. **Plot** categorical/numerical comparisons using a **bar plot** (`plt.bar()`).
8. **Plot** the relationship between two numerical variables using a **scatter plot** (`plt.scatter()`).
9. **Calculate** the correlation matrix for numerical attributes using `df.corr(numeric_only=True)`.
10. **Plot** the correlation matrix using a **Seaborn heatmap** (`sns.heatmap()`).
11. **Add** suitable titles, axis labels, legends, and display the plots (`plt.show()`).
12. **Stop.**

## Input

A dataset in CSV/Excel format containing suitable numerical and/or categorical attributes for visualization.

## Output

Line plot, bar plot, scatter plot, and Seaborn heatmap representing trends, comparisons, relationships, and correlations present in the dataset.

## Conclusion

Studied and implemented basic data visualization techniques using Matplotlib and Seaborn. The dataset was visualized using line, bar, scatter, and heatmap plots to understand trends, comparisons, relationships, and correlations.

## FAQs

1. **What type of relationship can be identified using a scatter plot?**
   * A scatter plot helps identify **positive linear**, **negative linear**, **non-linear (curved)**, or **no correlation** relationships between two continuous variables, as well as clusters and outliers.

2. **What does a heatmap represent in a correlation matrix?**
   * It visually represents the correlation coefficients (ranging from `-1` to `+1`) between every pair of numerical variables using color intensity—where values near `+1` indicate a strong positive correlation, values near `-1` indicate a strong negative correlation, and `0` indicates no linear correlation.

3. **What is the difference between Matplotlib and Seaborn?**
   * **Matplotlib** is a general-purpose, low-level plotting library requiring more manual customization for styling and complex statistical plots, whereas **Seaborn** is built on top of Matplotlib to offer a simpler, high-level syntax, built-in aesthetic themes, and native support for Pandas DataFrames and statistical visualizations.
