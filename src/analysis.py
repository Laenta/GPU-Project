from load_data import load_data
from numpy_part import numpy_results
from charts import line_chart, bar_chart, histogram, scatter


def average(cards, field):
    total = 0
    for card in cards:
        total += card[field]
    return total / len(cards)


def calculate(cards):
    known = []
    for card in cards:
        if card["fp32"] is not None:
            # Переводим TFLOPS в GFLOPS.
            gflops = card["fp32"] * 1000
            card["per_usd"] = gflops / card["price"]
            card["per_watt"] = gflops / card["tdp"]
            known.append(card)
    return known


# Например, при группировке по году groups[2022] содержит карты 2022 года.
def group_by(cards, field):
    groups = {}
    for card in cards:
        key = card[field]
        if key not in groups:
            groups[key] = []
        groups[key].append(card)
    return groups


def leader(scores):
    best = None
    for name in scores:
        if best is None or scores[name] > scores[best]:
            best = name
    return best


def compare_years(years):
    differences = []
    wins = 0
    for year in years:
        brands = group_by(years[year], "brand")
        if "AMD" in brands and "NVIDIA" in brands:
            amd = average(brands["AMD"], "per_usd")
            nvidia = average(brands["NVIDIA"], "per_usd")
            differences.append(amd - nvidia)
            if amd > nvidia:
                wins += 1

    if len(differences) == 0:
        return ["У AMD и NVIDIA нет общих лет выпуска"]

    difference = sum(differences) / len(differences)
    return [
        f"Общих лет выпуска у AMD и NVIDIA — {len(differences)}",
        f"Из них AMD впереди по GFLOPS/$ — {wins}",
        f"Средняя разность AMD минус NVIDIA при равном весе лет — {difference:+.2f} GFLOPS/$"
    ]


def brand_results(brands, lines):
    speed = {}
    per_usd = {}
    for brand in sorted(brands):
        group = brands[brand]
        speed[brand] = average(group, "fp32")
        per_usd[brand] = average(group, "per_usd")
        lines.append(f"{brand} ({len(group)} шт.) — {speed[brand]:.2f} TFLOPS, "
                     f"{per_usd[brand]:.2f} GFLOPS/$")

    lines.append(f"Лидер по среднему FP32 — {leader(speed)}")
    lines.append(f"Лидер по GFLOPS/$ — {leader(per_usd)}")
    diff = per_usd["AMD"] - per_usd["NVIDIA"]
    lines.append(f"Разность AMD минус NVIDIA — {diff:+.2f} GFLOPS/$")
    return per_usd


def year_results(years, lines):
    lines.append("")
    lines.append("Год | Моделей с FP32 | Среднее GFLOPS/Вт TDP")
    per_watt = {}
    for year in sorted(years):
        group = years[year]
        per_watt[year] = average(group, "per_watt")
        lines.append(f"{year} | {len(group):>14} | {per_watt[year]:.2f}")
    peak = leader(per_watt)
    lines.append(f"Максимум за период — {peak} год, {per_watt[peak]:.2f} GFLOPS/Вт")
    return per_watt


def main():
    cards = load_data()
    known = calculate(cards)
    brands = group_by(known, "brand")
    years = group_by(known, "year")

    lines = [
        f"Строк без заголовка — {len(cards)}",
        f"Известен FP32 — {len(known)}, пропусков — {len(cards) - len(known)}",
        f"Средняя стартовая цена — {average(cards, 'price'):.2f} $",
        f"Среднее GFLOPS/$ — {average(known, 'per_usd'):.2f}",
        f"Среднее GFLOPS/Вт TDP — {average(known, 'per_watt'):.2f}",
        "",
        "По производителям с известным FP32"
    ]

    per_usd = brand_results(brands, lines)
    lines.extend(compare_years(years))
    per_watt = year_results(years, lines)
    lines.append("")
    lines.extend(numpy_results(cards))

    with open("results/answers.txt", "w", encoding="utf-8") as file:
        for line in lines:
            print(line)
            file.write(line + "\n")

    line_chart(per_watt)
    bar_chart(brands, per_usd)
    histogram(cards)
    scatter(brands)


if __name__ == "__main__":
    main()
