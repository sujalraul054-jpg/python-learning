from sklearn.linear_model import LinearRegression
hours = [[1],[2],[3],[4],[5],[6]]
marks = [35 , 42 , 50 , 60 , 70 , 80]
model = LinearRegression()
model.fit(hours,marks)
prediction = model.predict([[4]])
print(prediction)