def best_slope(xs, ys):
    xx = 0
    xy = 0

    for i in range(len(xs)):
        xy += xs[i] * ys[i]
        xx += xs[i] ** 2

    return xy/xx