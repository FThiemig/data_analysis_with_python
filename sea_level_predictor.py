import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # Read data from file
    sea = pd.read_csv('epa-sea-level.csv')

    # Create scatter plot
    fig = plt.figure()
    plt.scatter(sea['Year'], sea['CSIRO Adjusted Sea Level'], s = 8)

    # Create first line of best fit
    pred1 = linregress(sea['Year'], sea['CSIRO Adjusted Sea Level'])
    x1 = np.arange(sea['Year'].min(), 2051, 1)
    y1 = pred1.intercept + pred1.slope*x1
    plt.plot(x1, y1, color = 'blue')

    # Create second line of best fit
    sea2 = sea[sea['Year'] >= 2000]
    pred2 = linregress(sea2['Year'], sea2['CSIRO Adjusted Sea Level'])
    x2 = np.arange(sea2['Year'].min(), 2051, 1)
    y2 = pred2.intercept + pred2.slope*x2
    plt.plot(x2, y2, color = 'firebrick')

    # Add labels and title
    plt.xlabel('Year')
    plt.ylabel('Sea Level (inches)')
    plt.title('Rise in Sea Level')
    
    # Save plot and return data for testing (DO NOT MODIFY)
    plt.savefig('sea_level_plot.png')
    return plt.gca()

#draw_plot()