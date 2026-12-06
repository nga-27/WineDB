""" Tabs for organizing wine data in spreadsheets """
from .by_drink_by_date import generate_by_drink_by_date_tab
from .by_food_pairing import generate_by_food_pairing_tab
from .by_grape_variety import generate_by_grape_variety_tab
from .by_keyword import generate_by_keyword_tab, generate_keyword_summary
from .by_region import generate_by_region_tab
from .regions_of_countries import generate_regions_of_countries_tab
from .by_type import generate_by_type_tab
from .consumed import generate_consumed_tab
from .by_location import generate_by_location_tab
from .easy_wine import generate_easy_wine_tab
from .cellar_pct import generate_wine_by_pct
from .charts import generate_wines_by_country_tab
