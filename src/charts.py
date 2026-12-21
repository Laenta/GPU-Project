import matplotlib.pyplot as plt

colors = {"AMD": "#c54d35", "NVIDIA": "#25765b", "Intel": "#356bc1"}


def save(fig, filename):
    fig.savefig("charts/" + filename, dpi=160, bbox_inches="tight")
    plt.close(fig)


def line_chart(per_watt):
    years = sorted(per_watt)
    values = []
    for year in years:
        values.append(per_watt[year])

    fig, ax = plt.subplots(figsize=(8, 4))
    ax.plot(years, values, marker="o")
    ax.set_title("Производительность на ватт TDP")
    ax.set_xlabel("Год выпуска")
    ax.set_ylabel("Среднее, GFLOPS/Вт TDP")
    ax.set_xticks(range(min(years), max(years) + 1, 2))
    ax.set_ylim(bottom=0)
    ax.grid(axis="y", alpha=0.3)
    save(fig, "by_year.png")


def bar_chart(brands, per_usd):
    labels = []
    values = []
    bar_colors = []
    for brand in sorted(brands):
        count = len(brands[brand])
        labels.append(f"{brand} ({count} шт.)")
        values.append(per_usd[brand])
        bar_colors.append(colors[brand])

    fig, ax = plt.subplots(figsize=(8, 4))
    bars = ax.bar(labels, values, color=bar_colors, width=0.6)
    ax.bar_label(bars, fmt="%.2f", padding=3)
    ax.set_ylim(0, max(values) * 1.15)
    ax.set_title("Производительность FP32 на доллар")
    ax.set_xlabel("Производитель и число моделей с FP32")
    ax.set_ylabel("Среднее, GFLOPS/$")
    save(fig, "by_brand.png")


def histogram(cards):
    prices = []
    for card in cards:
        prices.append(card["price"])

    fig, ax = plt.subplots(figsize=(8, 4))
    ax.hist(prices, bins=range(0, int(max(prices)) + 201, 200), edgecolor="white")
    ax.set_title("Распределение стартовых цен")
    ax.set_xlabel("Цена при выпуске, $")
    ax.set_ylabel("Количество моделей")
    save(fig, "prices.png")


def scatter(brands):
    fig, ax = plt.subplots(figsize=(8, 4))
    for brand in brands:
        prices = []
        speed = []
        for card in brands[brand]:
            prices.append(card["price"])
            speed.append(card["fp32"])
        ax.scatter(prices, speed, color=colors[brand], label=brand, alpha=0.8)

    ax.set_title("Цена и теоретическая производительность")
    ax.set_xlabel("Цена при выпуске, $")
    ax.set_ylabel("FP32, TFLOPS")
    ax.legend()
    save(fig, "price_fp32.png")
