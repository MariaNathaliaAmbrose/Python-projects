
# with open("weather_data.csv") as file:
#     data = file.readlines()
#
# import csv
# with open("weather_data.csv") as file:
#     data = csv.reader(file)
#     temperature = []
#     with open("weather_data.csv") as temp:
#         reader = csv.reader(temp)
#         next(reader)
#         for row in reader:
#             temperature.append(int(row[1]))
#         print(temperature)
#
#     for row in data:
#         print(row)
#
# import pandas
#
# data = pandas.read_csv("weather_data.csv")
# degree = data["temp"]
# data_list = degree.to_list()
# print(max(data_list))
# print(data.condition)
#
# print(data[data.temp == data.temp.max()])
# monday = data[data.day == "Monday"]
# cel = monday.temp[0]
# fahr = (cel *9/5) + 32
# print(fahr)
# data_dict = {
#     "students": ["Emmi","Joy","Ziya","Nathalie"],
#     "scores": [98, 98, 98, 100]
# }
# data = pandas.DataFrame(data_dict)
# data.to_csv("scores.csv")
# import pandas
# data = pandas.read_csv("2018_squirrel.csv")
# grey = len(data[data["Primary Fur Color"] == "Gray"])
# cinnamon = len(data[data["Primary Fur Color"] == "Cinnamon"])
# black = len(data[data["Primary Fur Color"] == "Black"])
#
# data_dict = {
#     "Fur Color":["Gray","Cinnamon","Black"],
#     "Count": [grey, cinnamon, black]
# }
# df = pandas.DataFrame(data_dict)
# df.to_csv("count_squirrel.csv")
