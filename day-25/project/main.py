import pandas

data = pandas.read_csv("../2018_Central_Park_Squirrel_Census_-_Squirrel_Data.csv")
data_dict = data.to_dict()
print(data[data["Primary Fur Color"] == "Red"]["Primary Fur Color"])

new_dict = {
    "Fur Color": ["Gray", "Red", "Black"],
    "Count": [
        len(data[data["Primary Fur Color"] == "Gray"]),
        len(data[data["Primary Fur Color"] == "Cinnamon"]),
        len(data[data["Primary Fur Color"] == "Black"]),
    ]
}

print(new_dict)

df = pandas.DataFrame(new_dict)
df.to_csv("./squirrel_count.csv")