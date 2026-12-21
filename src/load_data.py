def load_data():
    cards = []
    with open("data/source.csv", encoding="utf-8-sig") as file:
        header = file.readline().strip().split(",")

        for line in file:
            line = line.strip()
            if line == "":
                continue

            # В этом файле запятые только разделяют столбцы.
            parts = line.split(",")
            if len(parts) != len(header):
                raise ValueError("Неверное количество столбцов в CSV")

            row = {}
            for i in range(len(header)):
                row[header[i]] = parts[i].strip()

            card = {}
            card["brand"] = row["Manufacturer"]
            card["year"] = int(row["Released_Year"])
            card["price"] = float(row["MSRP_USD"])
            card["tdp"] = float(row["TDP_W"])

            # У части старых видеокарт нет данных о производительности.
            card["fp32"] = None
            if row["TFLOPS_FP32"] != "":
                card["fp32"] = float(row["TFLOPS_FP32"])

            cards.append(card)
    return cards
