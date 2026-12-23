def wrongness(forecast, actual):
    total = 0
    for i in range(len(actual)):
        total += (forecast[i] - actual[i]) ** 2
    return total / len(actual)