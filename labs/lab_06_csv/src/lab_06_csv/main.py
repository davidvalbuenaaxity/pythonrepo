import csv
import json
import logging
from pathlib import Path

logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)


def load_sales(file_path: Path) -> list[dict]:

    logging.info("Cargando ventas desde CSV")

    sales: list[dict] = []

    with open(file_path, newline="", encoding="utf-8") as file:

        reader = csv.DictReader(file)

        for row in reader:
            sales.append(row)

    return sales


def calculate_metrics(sales: list[dict]) -> dict[str, float]:

    metrics: dict[str, float] = {}

    for sale in sales:

        product = sale["product"]
        price = float(sale["price"])
        quantity = int(sale["quantity"])

        total = price * quantity

        if product not in metrics:
            metrics[product] = total
        else:
            metrics[product] += total

    return metrics


def export_json(data: dict, output_path: Path) -> None:

    logging.info("Exportando resultados a JSON")

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=2)


def main() -> None:

    csv_path = Path("data/sales.csv")
    output_path = Path("data/metrics.json")

    sales = load_sales(csv_path)

    metrics = calculate_metrics(sales)

    export_json(metrics, output_path)

    logging.info("Proceso completado")


if __name__ == "__main__":
    main()
