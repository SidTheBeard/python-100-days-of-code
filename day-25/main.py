# import csv

# with open("./weather_data.csv") as f:
    # weather = csv.reader(f)
    # temps = []
    # for row in weather:
        # if row[1] == "temp":
            # continue
        # temps.append(int(row[1]))

    # print(temps)
import pandas

data = pandas.read_csv("weather_data.csv")
# print(data['temp'])

data_dict = data.to_dict()
highest = data["temp"].max()
mon = data[data.day == "Monday"]
print(f"Average Temp was {data["temp"].mean()} over the {len(data["temp"])} days. The highest being {highest}")

print(mon.temp * 1.8 + 32)

data_to_save = pandas.DataFrame(data_dict)
data_to_save.to_csv("saved.csv")