def wrongness(forecast, actual):
    wrong = 0

    for index in range(len(forecast)):
        wrong += (forecast[index] - actual[index]) ** 2

    return wrong / len(actual)