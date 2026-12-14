from binance import Client
import pandas as pd

client = Client('ID', 'SECRET')



def getminutedata(symbol, b):
    frame = pd.DataFrame(client.get_historical_klines(symbol,'1d', '3 year ago UTC'))
    frame = pd.concat([frame.iloc[:,:6], frame.iloc[:,7:11]], axis=1)
    if b:
        frame.columns = ['Time', 'Open', 'High', 'Low', 'Close', 'Volume', 'Q_Volume_B', 'N_of_trades', 'TBB_Volume', 'TBQ_Volume']
        frame = pd.concat([frame['Time'], frame['Q_Volume_B']], axis=1)
    else:
        frame.columns = ['Time', 'Open', 'High', 'Low', 'Close', 'Volume', 'Q_Volume_E', 'N_of_trades', 'TBB_Volume', 'TBQ_Volume']
        frame = pd.concat([frame['Time'], frame['Q_Volume_E']], axis=1)
    
    frame = frame.astype(float)
    frame.Time = pd.to_datetime(frame.Time, unit='ms')
    return frame


data = pd.concat([getminutedata("BTCUSDT",1), getminutedata('ETHUSDT',0)], axis=1)
print(data)
data.to_csv("dane.csv")

"""
    frame.columns = ['Time', 'Open', 'High', 'Low', 'Close']
    frame[['Time', 'Open', 'High', 'Low','Close']] = frame[['Time', 'Open', 'High', 'Low','Close']].astype(float)
    frame.Time = pd.to_datetime(frame.Time,  unit = 'ms')
    return frame
"""

