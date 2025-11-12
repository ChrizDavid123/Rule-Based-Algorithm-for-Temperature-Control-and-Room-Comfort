import pandas as pd

# reading the .csv file
data = pd.read_csv("energydata_complete.csv")
data = data[['date','T1', 'RH_1']]

# Algorithm for finding the ideal temperature
def simple_rule(temp, humidity):
    if temp > 22 or humidity > 60:
        return "ON"
    elif temp < 20 or humidity < 30:
        return "OFF"
    else: 
        return "IDLE" 
    # stays idle in comfort zone
    
data['AC_Status_Simple'] = data.apply(lambda x: simple_rule(x['T1'], x['RH_1']), axis=1)
data['date'] = pd.to_datetime(data['date'])
# collecting and printing rows: 2000, 4000, 6000, etc.
print(data.iloc[[2,44,188,332,476,620,764,908,1052,1196]]) 

# ideal temperature: 20 - 22
# ideal humidity: 30 - 60