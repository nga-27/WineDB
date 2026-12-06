"""Spreadsheet charts and their supporting data."""
from collections import Counter
from typing import List

from openpyxl.chart import BarChart, Reference
from openpyxl.worksheet.worksheet import Worksheet

from app.db.database import WineSupply


def generate_wines_by_country_tab(wine_supplies: List[WineSupply]) -> List[dict]:
    """Generate wine-supply counts grouped by country."""
    wines_by_country: dict[str, Counter[str]] = {}
    for wine in wine_supplies:
        country_name = wine.country.name if wine.country else "Unknown"
        count_type = (
            "Consumed Wines"
            if wine.physical_location and wine.physical_location.name == "Consumed"
            else "Available Wines"
        )
        wines_by_country.setdefault(country_name, Counter())[count_type] += 1

    return [
        {
            "Country": country,
            "Available Wines": counts["Available Wines"],
            "Consumed Wines": counts["Consumed Wines"],
            "Total Wines": sum(counts.values()),
        }
        for country, counts in sorted(
            wines_by_country.items(),
            key=lambda item: (
                -sum(item[1].values()),
                item[0].lower(),
            ),
        )
    ]


def add_wines_by_country_chart(sheet: Worksheet) -> None:
    """Insert a bar chart using the country counts on the worksheet."""
    chart = BarChart()
    chart.type = "bar"
    chart.grouping = "stacked"
    chart.overlap = 100
    chart.style = 10
    chart.title = "Number of Wines by Country"
    chart.x_axis.title = "Number of Wines"
    chart.y_axis.title = "Country"

    data = Reference(sheet, min_col=2, max_col=3, min_row=1, max_row=sheet.max_row)
    categories = Reference(sheet, min_col=1, min_row=2, max_row=sheet.max_row)
    chart.add_data(data, titles_from_data=True)
    chart.set_categories(categories)
    chart.series[1].graphicalProperties.solidFill = "FF0000"
    sheet.add_chart(chart, "E2")