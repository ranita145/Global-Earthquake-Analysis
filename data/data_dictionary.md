# Dataset Dictionary

The prepared dataset contains 782 rows and 29 fields. This dictionary summarizes the supplied group report and CSV; the original data provider and detailed metadata conventions were not specified.

| Field | Type | Description |
| --- | --- | --- |
| title | Text | Event title or short description |
| magnitude | Numeric | Reported magnitude |
| date_time | Datetime text | Recorded event date and time |
| cdi | Integer | Community Decimal Intensity |
| mmi | Integer | Modified Mercalli Intensity |
| alert | Text | Recorded alert category |
| tsunami | Integer | Recorded binary tsunami flag |
| sig | Integer | Event significance score |
| net | Text | Reporting network |
| nst | Integer | Number of reporting stations |
| dmin | Numeric | Minimum distance to a station; refer to original metadata for units |
| gap | Numeric | Station azimuthal gap |
| magType | Text | Magnitude measurement type |
| depth | Numeric | Event depth in km |
| latitude | Numeric | Latitude in decimal degrees |
| longitude | Numeric | Longitude in decimal degrees |
| location | Text | Recorded location description |
| continent | Text | Recorded continent label; may contain inconsistencies |
| country | Text | Recorded country label; may contain inconsistencies |
| year | Integer | Year derived from date_time |
| month | Integer | Month number |
| month_name | Text | Month name |
| year_month | Text | Year-month grouping |
| tsunami_status | Text | Tsunami or No Tsunami label |
| magnitude_category | Text | Project-defined magnitude group |
| depth_category | Text | Project-defined depth group |
| risk_category | Text | Exploratory risk category based on magnitude and tsunami flag, not an official hazard assessment |
| location_tail | Text | Location-text component used for consistency check |
| location_country_potential_mismatch | Boolean | Flag of possible inconsistency between location text and country label; not independently confirmed |

