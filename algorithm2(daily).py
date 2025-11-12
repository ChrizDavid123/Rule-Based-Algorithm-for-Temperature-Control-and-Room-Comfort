import pandas as pd

# reading the .csv file
data = pd.read_csv("energydata_complete.csv")
data = data[['date','T1', 'RH_1', 'T_out']]

# Algorithm for finding the ideal temperature
def adaptive_rule(temp_in, humidity_in, temp_out):
    if temp_in > 22 and temp_out > 31 or humidity_in > 60: 
        return "ON"
    elif temp_in < 20 and temp_out < 25 or humidity_in < 30:
        return "OFF"
    else: 
        return "IDLE" 
    #stays idle in comfort zone
    
data['AC_Status_Adaptive'] = data.apply(lambda x: adaptive_rule(x['T1'], x['RH_1'], x['T_out']), axis=1)

# collecting and printing rows: 2000, 4000, 6000, etc.
print(data.iloc[[2,44,188,332,476,620,764,908,1052,1196]]) 

# ideal indoor temperature: 20 - 22
# ideal indoor humidity: 30 - 60
# ideal outdoor temperature: 25 - 31