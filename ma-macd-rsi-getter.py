import pandas as pd
import numpy as np

df = pd.read_csv("BDO Historical Data.csv")

#sort through date
df['Date'] = pd.to_datetime(df['Date'], format='%m/%d/%Y')
df = df.sort_values(by='Date', ascending=True)

#SMA
df['SMA_50'] = df['Price'].rolling(window=50, min_periods=1).mean()

# MACD
# 12 Day ema
df['EMA_12'] = df['Price'].ewm(span=12, adjust=False).mean()
# 26 day ema
df['EMA_26'] = df['Price'].ewm(span=26, adjust=False).mean()
# MACD line
df['MACD'] = df['EMA_12'] - df['EMA_26']

# RSI
df['Price_Change'] = df['Price'].diff()
df['Gain'] = df['Price_Change'].apply(lambda x: x if x > 0 else 0)
df['Loss'] = df['Price_Change'].apply(lambda x: abs(x) if x < 0 else 0)
df['Avg_Gain'] = df['Gain'].rolling(window=14, min_periods=1).mean()
df['Avg_Loss'] = df['Loss'].rolling(window=14, min_periods=1).mean()
df['RS'] = df['Avg_Gain'] / df['Avg_Loss']
df['RSI'] = 100 - (100 / (1 + df['RS']))

#housekeeping
df = df.drop(columns=['Price_Change', 'Gain', 'Loss', 'Avg_Gain', 'Avg_Loss', 'RS'])
#df = df.sort_values(by='Date', ascending=False)
#houskeeping

df.to_csv("BDO Historical Data.csv", index=False)

print("done")



'''import pandas as pd
import numpy as np

def calculate_indicators(csv_file):
    df = pd.read_csv(csv_file)

    #sort through date
    df['Date'] = pd.to_datetime(df['Date'], format='%m/%d/%Y')
    df = df.sort_values(by='Date', ascending=True)

    #SMA
    df['SMA_50'] = df['Price'].rolling(window=50, min_periods=1).mean()

    # MACD
    # 12 Day ema
    df['EMA_12'] = df['Price'].ewm(span=12, adjust=False).mean()
    # 26 day ema
    df['EMA_26'] = df['Price'].ewm(span=26, adjust=False).mean()
    # MACD line
    df['MACD'] = df['EMA_12'] - df['EMA_26']

    # RSI
    df['Price_Change'] = df['Price'].diff()
    df['Gain'] = df['Price_Change'].apply(lambda x: x if x > 0 else 0)
    df['Loss'] = df['Price_Change'].apply(lambda x: abs(x) if x < 0 else 0)
    df['Avg_Gain'] = df['Gain'].rolling(window=14, min_periods=1).mean()
    df['Avg_Loss'] = df['Loss'].rolling(window=14, min_periods=1).mean()
    df['RS'] = df['Avg_Gain'] / df['Avg_Loss']
    df['RSI'] = 100 - (100 / (1 + df['RS']))

    #housekeeping
    df = df.drop(columns=['Price_Change', 'Gain', 'Loss', 'Avg_Gain', 'Avg_Loss', 'RS'])
    #df = df.sort_values(by='Date', ascending=False)
    #houskeeping

    return df
def main():
    csv_file = 'BDO Historical Data.csv'
    updated_df = calculate_indicators(csv_file)
    if updated_df is not None: print("done")
if __name__ == "__main__":
    main()'''
