import yfinance as yf
from scipy.signal import argrelextrema
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


stock = input("What stock history do you want to look at?")
stockinterval = input("At what interval do you want to look at " + stock + " for? (ex: 1h)") #no spaces


stockForex = stock + "=X" #FOR FOREX ONLY

data = yf.download(stockForex, period="1mo", interval=stockinterval)

price = 1.7704

all_high = []
all_low = []

if isinstance(data.columns, pd.MultiIndex):
    data.columns = data.columns.get_level_values(0) #flattens 

all_high = np.array(data['High'].round(4))

all_low = np.array(data['Low'].round(4))


max_value = argrelextrema(all_high, np.greater, order=5)[0]
min_value = argrelextrema(all_low, np.less, order=5)[0]

print("Potential Resistance Lines:", all_high[max_value]) 
print("Potential Support Lines:", all_low[min_value])

current_price = data["Close"].iloc[-1]
closest_res_price = None
closest_sup_price = None
difference_res = float("inf") #finds the smallest possible positive difference bc its starting at infinity
difference_sup = float("inf")

for i in max_value:
    diff =  all_high[i] - current_price
    if (diff > 0 and diff < difference_res):
        difference_res = diff
        closest_res_price = all_high[i]

for i in min_value:
    diff =  current_price - all_low[i]
    if(diff > 0 and diff < difference_sup):
        difference_sup = diff
        closest_sup_price = all_low[i]

print("closest resistance line is: " + str(closest_res_price))
print("closest support line is: " + str(closest_sup_price))

plt.figure(figsize = (10,10))
plt.plot(data.index, data["Close"], label = "Closing Prices")
plt.title("Graph of All Resistance and Support Prices")
plt.xlabel("Date")
plt.ylabel("Price")

if (closest_res_price != None):
    plt.hlines(closest_res_price, data.index[0], data.index[-1], colors = "red", linestyles= "dashed")

if (closest_sup_price != None):
    plt.hlines(closest_sup_price, data.index[0], data.index[-1], colors = "green", linestyles= "dashed")
plt.legend()
plt.show()

