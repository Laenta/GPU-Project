import numpy as np


def numpy_results(cards):
    prices = []
    rows = []
    for card in cards:
        prices.append(card["price"])
        rows.append([card["price"], card["tdp"]])

    values = np.array(prices)
    above_average = values[values > values.mean()]
    table = np.array(rows)

    return [
        "NumPy • стартовая цена в долларах",
        f"Форма массива — {values.shape}",
        f"Среднее — {values.mean():.2f}, максимум — {values.max():.2f}",
        f"Моделей дороже среднего — {len(above_average)}",
        f"Форма таблицы (цена, TDP) — {table.shape}",
        "Первые три строки и два столбца",
        str(table[:3, :2])
    ]
