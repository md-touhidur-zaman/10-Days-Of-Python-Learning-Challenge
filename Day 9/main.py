import pandas

data = pandas.read_csv("./Day 9/Data.csv")

Primary_Fur_Color_Gray = len(data[data["Primary Fur Color"] == "Gray"])
Primary_Fur_Color_Cinnamon = len(data[data["Primary Fur Color"] == "Cinnamon"])
Primary_Fur_Color_Black = len(data[data["Primary Fur Color"] == "Black"])

data_dict = {
    "Colors Name": ["Gray", "Cinnamon", "Black"],
    "Count" : [Primary_Fur_Color_Gray, Primary_Fur_Color_Cinnamon, Primary_Fur_Color_Black]
}

dataFrameOfNewData = pandas.DataFrame(data_dict)

dataFrameOfNewData.to_csv("./Day 9/Color_Count.csv")


print(dataFrameOfNewData)