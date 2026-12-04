weather = (1, 0, 0, 0, 1, 1, 0,1)

rainy = 0
sunny = 0

for i in weather:
    if i == 0:
        sunny += 1
    else:
        rainy += 1

print(sunny, rainy)

if rainy > sunny:
    print("Prediction: There will be more rain than sun")
elif rainy == sunny:
    print("Prediction: It will be rainy and sunny equally")
else:
    print("Prediction: There will be more sun than rain")

