# Global Earthquake Data Visualization & Analysis

An interactive Tableau portfolio project exploring the geographic distribution, historical trends, magnitude, depth, and tsunami status of recorded earthquakes.

**Course:** Data Visualization (IS402) · Universitas Multimedia Nusantara  
**Project period:** February – June 2026  
**Project type:** Academic group project (four members)  
**My role:** Project Leader · Main Analyst · Main Report Writer  
**Tools:** Python, Pandas, Google Colab, Tableau Desktop

**Download:** [Tableau packaged workbook (.twbx)](tableau/Earthquake-Analytics.twbx) · [Prepared dataset (.csv)](data/earthquake_dataset_prepared_for_tableau.csv) · [Data dictionary](data/data_dictionary.md)

---

## Business Understanding

### Problem Description

Earthquake data combines geographic coordinates, time, magnitude, depth, intensity, and tsunami indicators. A flat table makes it difficult to explore how these variables relate, compare groups of recorded events, and communicate spatial or temporal patterns to non-technical audiences.

This project uses visual analytics and data storytelling to turn a historical earthquake dataset into a structured, interactive analytical experience.

### Goals and Project Objectives

- Explore the geographic distribution of earthquake records using latitude and longitude.
- Identify dominant magnitude categories and compare recorded events by country.
- Analyze annual trends, year-over-year changes, and historical-pattern forecasts.
- Examine the magnitude–depth relationship, tsunami indicators, and exploratory clusters.
- Communicate insights through three interactive dashboards and a six-point Tableau Story.

## Data Understanding

The group worked with a historical earthquake CSV covering 2001–2022. Data preparation increased the number of fields from 19 to 29 while retaining 782 records.

| Metric | Value |
| --- | ---: |
| Earthquake records | 782 |
| Historical coverage | 2001–2022 |
| Original fields | 19 |
| Prepared fields | 29 |
| Recorded country labels | 49 |
| Recorded continent labels | 6 |
| Magnitude range | 6.5–9.1 |
| Mean magnitude | 6.94 |
| Depth range | 2.7–670.81 km |
| Mean depth | 75.88 km |

The dataset contains selected earthquakes in the stated magnitude range, not a complete census of all global earthquake activity.

### Key Variables

| Area | Fields | Analytical purpose |
| --- | --- | --- |
| Spatial | latitude, longitude, country, continent, location | Map distribution and compare recorded locations |
| Temporal | date_time, year, month, year_month | Examine historical trends and annual changes |
| Severity | magnitude, depth, cdi, mmi, sig | Compare event strength, depth and supporting indicators |
| Tsunami | tsunami, tsunami_status | Compare records with and without a tsunami flag |
| Derived categories | magnitude_category, depth_category, risk_category | Group records for dashboard analysis |
| Data quality | location_tail, location_country_potential_mismatch | Flag potential location-label inconsistencies |

The complete field reference is available in the [data dictionary](data/data_dictionary.md).

## Data Preparation

Using Python and Pandas in Google Colab, the team examined the dataset structure, field types, missing values, duplicate rows, descriptive statistics, outliers, and geographic consistency.

- **Missing values:** none in the prepared CSV.
- **Full-row duplicates:** none in the prepared CSV.
- **Outliers:** extreme magnitude and depth values were retained because they can represent meaningful earthquake events.
- **Geographic consistency:** 357 of 782 rows (45.65%) are flagged as potential location–country mismatches. This flag indicates possible inconsistency, not confirmed erroneous records. Coordinate-based visualization was prioritized, and country labels require geographic validation.
- **Feature engineering:** datetime components, tsunami labels, magnitude and depth bands, risk categories, and geographic consistency indicators were added.

The prepared CSV is preserved as embedded in the supplied Tableau workbook. An additional [portfolio data audit](analysis/validate_dataset.py) verifies the reported summaries directly from this CSV.

### Analytical Categories

| Category | Rules used in the project |
| --- | --- |
| Magnitude | Moderate: 6.0–6.9; Strong: 7.0–7.9; Major: 8.0 or higher |
| Depth | Shallow: below 70 km; Intermediate: 70–300 km; Deep: above 300 km |
| Tsunami status | 0 = No Tsunami; 1 = Tsunami, as recorded in the dataset |
| Exploratory risk | High: magnitude ≥ 8 or tsunami flag = 1; Medium: magnitude ≥ 7 with no tsunami flag and below 8; Lower: remaining records |

These are project-specific analytical labels, not official hazard or risk classifications.

## Methodology

```mermaid
flowchart TD
    A[Historical earthquake CSV] --> B[Data exploration and quality checks]
    B --> C[Data cleaning and feature engineering]
    C --> D[Prepared dataset]
    D --> E[Tableau calculated fields and visual analysis]
    E --> F[Earthquake Overview]
    E --> G[Trend and Forecast]
    E --> H[Risk and Clustering]
    F --> I[Tableau Story]
    G --> I
    H --> I
    I --> J[Dashboard testing and final insights]
```

### Tableau Calculated Fields

| Calculated field | Formula or approach |
| --- | --- |
| Earthquake Year | YEAR([date_time]) |
| Tsunami Status | IF [tsunami] = 1 THEN "Tsunami" ELSE "No Tsunami" END |
| Magnitude Category | Conditional grouping based on magnitude thresholds |
| Earthquakes per Country | FIXED level-of-detail expression counting titles by recorded country |
| Annual Change | Percent difference from the previous year's record count |

## Interactive Dashboards

### 1. Earthquake Overview Dashboard

![Original Earthquake Overview Dashboard from the supplied Tableau workbook](assets/earthquake-overview.png)

**Analytical questions**

- Where are records geographically concentrated?
- Which recorded country labels have the highest counts?
- Which magnitude category is most common?

**Visualizations and interaction**

- Geographic map positioned using latitude and longitude, with marker size based on magnitude and color by tsunami status.
- Top 10 countries by recorded event count.
- Magnitude category distribution.
- Country-selection filter actions update related visuals. The screenshot shows Indonesia selected, so the category visualization reflects the selected state rather than the full dataset.

**Key findings**

Moderate earthquakes are the largest category in the full dataset (499 of 782 records, 63.81%). Indonesia is the most frequent country label (408 records); however, the large number of potential geographic mismatches means this is a dataset-label result, not a verified national earthquake ranking. The coordinate map is more useful for reviewing spatial patterns.

### 2. Earthquake Trend & Forecast Dashboard

![Original Earthquake Trend and Forecast Dashboard from the supplied Tableau workbook](assets/trend-and-forecast.png)

**Analytical questions**

- How did annual earthquake record counts change over the historical period?
- Which years show notable increases or decreases?
- What does a historical-pattern forecast suggest about the recorded series?

**Visualizations**

- Annual earthquake count line chart with a trend line.
- Year-over-year percentage change bar chart.
- Tableau forecast with a shaded 95% prediction band.

**Key findings**

The annual record counts fluctuate rather than rising consistently. The largest annual counts in the prepared dataset are 53 in both 2013 and 2015. The highest year-over-year increase is approximately 70.97% in 2013; the largest decrease is approximately 32.43% in 2008. The Tableau forecast visual is an illustrative projection of historical record counts, not a prediction of future earthquake events, occurrence times, locations, or magnitudes.

See the [annual record counts](results/annual_counts.csv) for the underlying tabulation.

### 3. Earthquake Risk & Clustering Dashboard

![Original Earthquake Risk and Clustering Dashboard from the supplied Tableau workbook](assets/risk-and-clustering.png)

**Analytical questions**

- How do magnitude and depth vary across the dataset?
- Which patterns of earthquake characteristics can be explored through clustering?
- How do records with and without tsunami flags differ in count?

**Visualizations and interaction**

- Magnitude vs. average depth scatter plot with risk and tsunami encodings.
- Tableau clustering visualization exploring magnitude and depth patterns, using the workbook's saved exploratory cluster groups.
- Tsunami status comparison bar chart.
- Tsunami-status filter actions update the scatter and cluster views.

During refinement, average depth replaced inappropriate summed depth and event details were added to the scatter plot to better represent individual records. Cluster labels are exploratory visual groupings rather than independently validated scientific categories.

**Key findings**

| Indicator | Count | Share of dataset |
| --- | ---: | ---: |
| Shallow earthquakes | 619 | 79.16% |
| Records with tsunami flag | 304 | 38.87% |
| Records without tsunami flag | 478 | 61.13% |
| Project-defined high-risk records | 322 | 41.18% |

The magnitude–depth scatter illustrates that larger-magnitude records occur across different depths. The tsunami comparison supports descriptive analysis but does not establish a probability of future tsunamis.

## Tableau Story

The workbook contains a six-point Tableau Story that communicates the analysis as a coherent sequence rather than a collection of standalone charts:

1. Project Background
2. Dataset & Analytical Questions
3. Earthquake Overview
4. Trend & Forecast Analysis
5. Risk & Clustering Analysis
6. Final Insight & Conclusion

## My Contribution

As the project leader, main analyst, and main report writer, I coordinated a four-member team and contributed across the project lifecycle:

- Defined the problem context, research objectives, scope, and analytical questions.
- Reviewed dataset selection, quality checks, and the suitability of prepared fields for dashboard analysis.
- Collaborated on the analytical structure, dashboard design, and iterative refinement of Tableau visualizations.
- Co-developed the Tableau Story narrative, interpreted insights, and coordinated dashboard testing and final validation.
- Consolidated the project report, conclusions, recommendations, and presentation narrative.

This was collaborative work: other team members led data preparation, Tableau dashboard development, and risk/clustering visualization. The workbook and dashboards represent the group's shared output.

## Conclusion & Recommendations

The project demonstrates how visual analytics can transform a multivariate earthquake dataset into an accessible interactive story. The three dashboards highlight geographic patterns, historical count fluctuations, dominant magnitude and depth groups, and tsunami-status differences.

For future improvements:

- Validate potential country–location mismatches against coordinates before publishing geographic rankings.
- Verify the original data provider, source coverage, and metadata definitions.
- Extend the historical dataset and validate time-series estimates against subsequent observations.
- Evaluate cluster quality and stability before treating the exploratory groups as scientific classifications.

The dashboard is an academic descriptive analysis. It is not a real-time monitoring, earthquake early-warning, or disaster-risk prediction system.

## How to View the Project

1. Download the [Tableau packaged workbook](tableau/Earthquake-Analytics.twbx).
2. Open the file in Tableau Desktop using a version compatible with the original workbook (created with Tableau 2025.3.2).
3. Select the three dashboard tabs or the **Earthquake Story** tab to explore the original filters, tooltips, and visualizations.

The images above are original static previews. GitHub displays the README and images directly; the interactive Tableau workbook requires compatible Tableau software. A verified public Tableau dashboard URL is not currently included.

### Optional: Reproduce the Portfolio Data Summary

The audit script is an additional check for this portfolio edition; it is not the original Google Colab notebook.

```bash
pip install -r requirements.txt
python analysis/validate_dataset.py
```

It produces the [dataset summary](results/dataset_summary.csv), [category distributions](results/category_distributions.csv), and [annual record counts](results/annual_counts.csv) from the prepared CSV.

## Repository Contents

```text
Global-Earthquake-Analysis/
├── README.md
├── assets/
│   ├── earthquake-overview.png
│   ├── trend-and-forecast.png
│   └── risk-and-clustering.png
├── tableau/
│   └── Earthquake-Analytics.twbx
├── data/
│   ├── earthquake_dataset_prepared_for_tableau.csv
│   └── data_dictionary.md
├── analysis/
│   └── validate_dataset.py
├── results/
│   ├── dataset_summary.csv
│   ├── category_distributions.csv
│   └── annual_counts.csv
└── requirements.txt
```

## Project Sources and Credit

- Group 6 academic report, *Analisis Visual Data Gempa Bumi Global Berdasarkan Sebaran Lokasi, Tren Waktu, Magnitude, Depth, dan Status Tsunami* (2026).
- Original group Tableau workbook, dashboard images, and prepared dataset.
- Dataset provider and redistribution terms were not specified in the supplied report. Confirm the dataset and group project's publication permissions before distributing them publicly.
