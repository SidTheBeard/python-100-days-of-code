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
print(data['temp'])