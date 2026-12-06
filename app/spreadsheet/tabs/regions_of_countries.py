"""Tab to list each country and its regions."""
from typing import Dict, List

from app.db.database import Country, Region


def generate_regions_of_countries_tab(countries: List[Country],
                                      regions: List[Region]) -> List[dict]:
    """Generate the 'Regions of Countries' tab of the spreadsheet."""
    tab_data: List[dict] = []
    regions_by_country: Dict[str, List[Region]] = {}
    for region in regions:
        if region.country_id:
            regions_by_country.setdefault(region.country_id, []).append(region)

    sorted_countries = sorted(countries, key=lambda item: item.name.lower())
    for country_index, country in enumerate(sorted_countries):
        tab_data.append({
            "Country": country.name,
            "Region": "",
            "Description": "",
        })
        country_regions = sorted(
            regions_by_country.get(country.country_id, []),
            key=lambda item: item.name.lower(),
        )
        for region in country_regions:
            tab_data.append({
                "Country": "",
                "Region": region.name,
                "Description": region.description or "",
            })
        if country_index < len(sorted_countries) - 1:
            tab_data.append({"Country": "", "Region": "", "Description": ""})

    return tab_data