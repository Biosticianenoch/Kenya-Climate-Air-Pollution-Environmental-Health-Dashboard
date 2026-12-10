
import os
import numpy as np
import pandas as pd

## ============================================================
## 1. PROJECT CONFIGURATION
## ============================================================

OUTPUT_DIR = (
    r"C:\Users\ADMIN\OneDrive\Desktop\Streamlit"
    r"\Kenya Climate Change Air Pollution and Environmental Health Intelligence Dashboard"
)

os.makedirs(OUTPUT_DIR, exist_ok=True)

np.random.seed(42)

START_DATE = "2018-01-01"
END_DATE = "2025-12-01"

months = pd.date_range(
    start=START_DATE,
    end=END_DATE,
    freq="MS"
)

## ============================================================
## 2. KENYA COUNTY REFERENCE DATA
## ============================================================

counties = [
    ("Baringo", -0.46, 35.96, 666763),
    ("Bomet", -0.78, 35.34, 875689),
    ("Bungoma", 0.57, 34.56, 1670570),
    ("Busia", 0.46, 34.11, 893681),
    ("Elgeyo-Marakwet", 0.80, 35.50, 454480),
    ("Embu", -0.54, 37.45, 608599),
    ("Garissa", -0.45, 39.64, 841353),
    ("Homa Bay", -0.62, 34.47, 1131950),
    ("Isiolo", 0.35, 37.58, 268002),
    ("Kajiado", -2.10, 36.78, 1117840),
    ("Kakamega", 0.28, 34.75, 1867579),
    ("Kericho", -0.37, 35.28, 901777),
    ("Kiambu", -1.17, 36.83, 2417735),
    ("Kilifi", -3.22, 39.85, 1453787),
    ("Kirinyaga", -0.50, 37.28, 610411),
    ("Kisii", -0.68, 34.78, 1266860),
    ("Kisumu", -0.10, 34.76, 1155574),
    ("Kitui", -1.37, 38.01, 1130139),
    ("Kwale", -4.18, 39.46, 866820),
    ("Laikipia", 0.36, 36.78, 518560),
    ("Lamu", -2.27, 40.90, 143920),
    ("Machakos", -1.52, 37.26, 1421932),
    ("Makueni", -2.26, 37.83, 987653),
    ("Mandera", 3.94, 41.86, 867457),
    ("Marsabit", 2.33, 37.99, 459785),
    ("Meru", 0.05, 37.65, 1545714),
    ("Migori", -1.06, 34.47, 1116436),
    ("Mombasa", -4.04, 39.67, 1208333),
    ("Murang'a", -0.78, 37.04, 1056640),
    ("Nairobi", -1.29, 36.82, 4397073),
    ("Nakuru", -0.30, 36.08, 2162202),
    ("Nandi", 0.18, 35.13, 885711),
    ("Narok", -1.09, 35.87, 1157873),
    ("Nyamira", -0.56, 34.93, 605576),
    ("Nyandarua", -0.18, 36.52, 638289),
    ("Nyeri", -0.42, 36.95, 759164),
    ("Samburu", 1.22, 36.95, 310327),
    ("Siaya", 0.06, 34.29, 993183),
    ("Taita-Taveta", -3.32, 38.48, 340671),
    ("Tana River", -1.52, 40.12, 315943),
    ("Tharaka-Nithi", -0.30, 37.98, 393177),
    ("Trans Nzoia", 1.06, 34.95, 990341),
    ("Turkana", 3.12, 35.60, 926976),
    ("Uasin Gishu", 0.51, 35.27, 1163186),
    ("Vihiga", 0.08, 34.72, 590013),
    ("Wajir", 1.75, 40.06, 781263),
    ("West Pokot", 1.62, 35.35, 621241)
]

county_df = pd.DataFrame(
    counties,
    columns=[
        "county",
        "latitude",
        "longitude",
        "baseline_population_reference"
    ]
)

county_df["population_reference_note"] = (
    "Approximate baseline reference for illustrative scaling only."
)

## ============================================================
## 3. GENERATE MONTHLY ENVIRONMENTAL AND HEALTH DATA
## ============================================================

records = []

urban_counties = {
    "Nairobi": 1.00,
    "Mombasa": 0.80,
    "Kisumu": 0.65,
    "Nakuru": 0.55,
    "Kiambu": 0.65,
    "Machakos": 0.40,
    "Uasin Gishu": 0.50
}

for county, latitude, longitude, baseline_population in counties:

    urbanicity = urban_counties.get(
        county,
        np.random.uniform(0.12, 0.42)
    )

    base_pm25 = (
        9 + 13 * urbanicity + np.random.normal(0, 1.8)
    )

    base_temperature = (
        24 - 0.006 * abs(latitude * 100)
        + np.random.normal(0, 1)
    )

    for month in months:

        year = month.year
        month_number = month.month

        ## Climate seasonality

        seasonal_temperature = (
            2.2 * np.sin(
                2 * np.pi * (month_number - 3) / 12
            )
        )

        rainfall = max(
            0,
            65
            + 65 * np.sin(
                2 * np.pi * (month_number - 3) / 12
            )
            + np.random.normal(0, 22)
        )

        ## Higher rainfall tendency in western Kenya

        if county in [
            "Kisumu", "Kakamega", "Busia", "Siaya"
        ]:
            rainfall *= 1.2

        temperature = (
            base_temperature
            + seasonal_temperature
            + 0.025 * (year - 2018)
            + np.random.normal(0, 0.9)
        )

        humidity = np.clip(
            58 + 0.22 * rainfall + np.random.normal(0, 6),
            25,
            98
        )

        wind_speed = np.clip(
            8 + np.random.normal(0, 2.2),
            1,
            20
        )

        ## Air pollution indicators

        pm25 = max(
            3,
            base_pm25
            + max(0, 30 - wind_speed) * 0.05
            + (5 if rainfall < 25 else -2 if rainfall > 130 else 0)
            + np.random.normal(0, 3)
        )

        pm10 = max(
            pm25 + 2,
            pm25 * 1.65 + np.random.normal(0, 3)
        )

        no2 = max(
            0.5,
            5 + 12 * urbanicity + np.random.normal(0, 2)
        )

        ## Illustrative AQI proxy, not official regulatory AQI

        aqi = np.clip(
            25 + pm25 * 2.2 + np.random.normal(0, 8),
            10,
            250
        )

        ## Population estimates

        population = int(
            baseline_population
            * (1.022 ** (year - 2019 + (month_number - 1) / 12))
        )

        ## Population exposure estimates

        exposed_percentage = np.clip(
            12
            + urbanicity * 48
            + (pm25 - 10) * 1.3
            + np.random.normal(0, 4),
            5,
            95
        )

        exposed_population = int(
            population * exposed_percentage / 100
        )

        ## Illustrative health indicators

        respiratory_rate = max(
            30,
            350
            + (pm25 - 10) * 12
            + (temperature - 24) * 5
            + np.random.normal(0, 35)
        )

        asthma_rate = max(
            5,
            95
            + (pm25 - 10) * 4
            + np.random.normal(0, 12)
        )

        cardiovascular_rate = max(
            10,
            180
            + (pm25 - 10) * 5
            + (temperature - 24) * 3
            + np.random.normal(0, 20)
        )

        ## Convert annualized rates to illustrative monthly counts

        respiratory_count = int(
            population * respiratory_rate / 100000 / 12
        )

        asthma_count = int(
            population * asthma_rate / 100000 / 12
        )

        cardiovascular_count = int(
            population * cardiovascular_rate / 100000 / 12
        )

        records.append({

            "month": month,
            "year": year,
            "month_number": month_number,

            "county": county,
            "latitude": latitude,
            "longitude": longitude,

            "population_estimate": population,
            "urbanicity_index": round(urbanicity, 3),

            "mean_temperature_c": round(temperature, 2),
            "rainfall_mm": round(rainfall, 2),
            "relative_humidity_pct": round(humidity, 2),
            "wind_speed_kmh": round(wind_speed, 2),

            "pm25_ug_m3": round(pm25, 2),
            "pm10_ug_m3": round(pm10, 2),
            "no2_ug_m3": round(no2, 2),
            "aqi_estimate": round(aqi, 2),

            "population_exposed_elevated_pm25_pct": round(
                exposed_percentage, 2
            ),

            "population_exposed_elevated_pm25_est": (
                exposed_population
            ),

            "respiratory_consultation_rate_per_100k_year": round(
                respiratory_rate, 2
            ),

            "respiratory_consultations_est": respiratory_count,

            "asthma_consultation_rate_per_100k_year": round(
                asthma_rate, 2
            ),

            "asthma_consultations_est": asthma_count,

            "cardiovascular_admission_rate_per_100k_year": round(
                cardiovascular_rate, 2
            ),

            "cardiovascular_admissions_est": cardiovascular_count

        })

## ============================================================
## 4. CREATE MAIN INTEGRATED DATASET
## ============================================================

data = pd.DataFrame(records)

data["pm25_above_who_annual_guideline_flag"] = (
    data["pm25_ug_m3"] > 5
)

data["pm10_above_who_annual_guideline_flag"] = (
    data["pm10_ug_m3"] > 15
)

data["heat_month_flag"] = (
    data["mean_temperature_c"] >= 30
)

data["pm25_category"] = pd.cut(
    data["pm25_ug_m3"],
    bins=[-np.inf, 5, 15, 25, np.inf],
    labels=["<=5", "5-15", "15-25", ">25"]
).astype(str)

## ============================================================
## 5. CREATE SPECIALIZED DATASETS
## ============================================================

air_quality = data[[
    "month",
    "year",
    "month_number",
    "county",
    "latitude",
    "longitude",
    "pm25_ug_m3",
    "pm10_ug_m3",
    "no2_ug_m3",
    "aqi_estimate",
    "pm25_category",
    "pm25_above_who_annual_guideline_flag",
    "pm10_above_who_annual_guideline_flag"
]].copy()

climate = data[[
    "month",
    "year",
    "month_number",
    "county",
    "latitude",
    "longitude",
    "mean_temperature_c",
    "rainfall_mm",
    "relative_humidity_pct",
    "wind_speed_kmh",
    "heat_month_flag"
]].copy()

population_exposure = data[[
    "month",
    "year",
    "county",
    "latitude",
    "longitude",
    "population_estimate",
    "urbanicity_index",
    "pm25_ug_m3",
    "population_exposed_elevated_pm25_pct",
    "population_exposed_elevated_pm25_est"
]].copy()

health_outcomes = data[[
    "month",
    "year",
    "county",
    "population_estimate",
    "pm25_ug_m3",
    "mean_temperature_c",
    "respiratory_consultation_rate_per_100k_year",
    "respiratory_consultations_est",
    "asthma_consultation_rate_per_100k_year",
    "asthma_consultations_est",
    "cardiovascular_admission_rate_per_100k_year",
    "cardiovascular_admissions_est"
]].copy()

## ============================================================
## 6. CREATE DATA DICTIONARY
## ============================================================

descriptions = {
    "month": "Month-start date for each county-month observation.",
    "county": "Name of the Kenyan county.",
    "latitude": "Approximate county reference latitude.",
    "longitude": "Approximate county reference longitude.",
    "population_estimate": "Illustrative population projection, not official population data.",
    "urbanicity_index": "Illustrative index ranging from 0 to 1.",
    "mean_temperature_c": "Estimated monthly mean temperature in degrees Celsius.",
    "rainfall_mm": "Estimated monthly rainfall in millimetres.",
    "relative_humidity_pct": "Estimated relative humidity percentage.",
    "wind_speed_kmh": "Estimated wind speed in kilometres per hour.",
    "pm25_ug_m3": "Estimated PM2.5 concentration in micrograms per cubic metre.",
    "pm10_ug_m3": "Estimated PM10 concentration in micrograms per cubic metre.",
    "no2_ug_m3": "Estimated nitrogen dioxide concentration.",
    "aqi_estimate": "Illustrative AQI proxy, not a formal regulatory AQI calculation.",
    "population_exposed_elevated_pm25_pct": "Illustrative percentage exposed to elevated PM2.5.",
    "population_exposed_elevated_pm25_est": "Illustrative estimated number exposed.",
    "respiratory_consultation_rate_per_100k_year": "Illustrative annualized respiratory consultation rate per 100,000.",
    "respiratory_consultations_est": "Illustrative monthly respiratory consultation count.",
    "asthma_consultation_rate_per_100k_year": "Illustrative annualized asthma consultation rate per 100,000.",
    "asthma_consultations_est": "Illustrative monthly asthma consultation count.",
    "cardiovascular_admission_rate_per_100k_year": "Illustrative annualized cardiovascular admission rate per 100,000.",
    "cardiovascular_admissions_est": "Illustrative monthly cardiovascular admission count.",
    "pm25_above_who_annual_guideline_flag": "Descriptive comparison against the WHO annual PM2.5 guideline; not an annual compliance assessment.",
    "pm10_above_who_annual_guideline_flag": "Descriptive comparison against the WHO annual PM10 guideline; not an annual compliance assessment.",
    "heat_month_flag": "Illustrative flag for monthly mean temperature >=30 degrees Celsius.",
    "pm25_category": "Descriptive PM2.5 concentration band."
}

dictionary = pd.DataFrame([
    {
        "variable": column,
        "description": descriptions.get(
            column,
            "Calendar, geographic or derived analytical variable."
        )
    }
    for column in data.columns
])

## ============================================================
## 7. EXPORT CSV FILES
## ============================================================

datasets = {
    "kenya_environment_health_monthly.csv": data,
    "air_quality_data.csv": air_quality,
    "climate_data.csv": climate,
    "population_exposure_data.csv": population_exposure,
    "health_outcomes_data.csv": health_outcomes,
    "county_reference.csv": county_df,
    "data_dictionary.csv": dictionary
}

for filename, dataset in datasets.items():

    filepath = os.path.join(
        OUTPUT_DIR,
        filename
    )

    dataset.to_csv(
        filepath,
        index=False
    )

    print("Saved:", filename)

## ============================================================
## 8. CREATE EXCEL WORKBOOK
## ============================================================

excel_path = os.path.join(
    OUTPUT_DIR,
    "kenya_environment_health_dashboard.xlsx"
)

with pd.ExcelWriter(
    excel_path,
    engine="openpyxl"
) as writer:

    data.to_excel(
        writer,
        sheet_name="Monthly_Data",
        index=False
    )

    air_quality.to_excel(
        writer,
        sheet_name="Air_Quality",
        index=False
    )

    climate.to_excel(
        writer,
        sheet_name="Climate",
        index=False
    )

    population_exposure.to_excel(
        writer,
        sheet_name="Population_Exposure",
        index=False
    )

    health_outcomes.to_excel(
        writer,
        sheet_name="Health_Outcomes",
        index=False
    )

    county_df.to_excel(
        writer,
        sheet_name="County_Reference",
        index=False
    )

    dictionary.to_excel(
        writer,
        sheet_name="Data_Dictionary",
        index=False
    )

print("Excel workbook created successfully.")

## ============================================================
## 9. CREATE PROJECT README
## ============================================================

readme = """
KENYA CLIMATE CHANGE, AIR POLLUTION AND ENVIRONMENTAL
HEALTH INTELLIGENCE DASHBOARD

DATASET PERIOD
January 2018 - December 2025

GEOGRAPHIC COVERAGE
47 counties in Kenya.

DATA FREQUENCY
Monthly county-level observations.

MAIN DATASET
kenya_environment_health_monthly.csv

SPECIALIZED DATASETS
1. air_quality_data.csv
2. climate_data.csv
3. population_exposure_data.csv
4. health_outcomes_data.csv
5. county_reference.csv
6. data_dictionary.csv

EXCEL WORKBOOK
kenya_environment_health_dashboard.xlsx

SIX DASHBOARD SECTIONS
1. Executive Overview
2. Air Quality Surveillance
3. Climate and Meteorological Trends
4. Geographic Exposure and Population Assessment
5. Environmental Health Outcomes
6. Exposure-Response and Health Impact Exploration

IMPORTANT DATA LIMITATIONS

This is an illustrative demonstration dataset. Environmental
measurements, population estimates, exposure estimates and health
indicators are simulated or estimated for dashboard development.

These are NOT official Kenyan air quality, meteorological,
population, hospital, morbidity or mortality observations.

No real patient records are included.

The AQI field is an illustrative proxy and is not a formal
regulatory AQI calculation.

The WHO guideline flags compare monthly illustrative estimates
with annual guideline reference values. They must not be
interpreted as formal annual compliance assessments.

The health indicators are illustrative annualized rates and
derived monthly counts. They are not observed health facility data.

Associations and model results generated from these data do not
establish causality and must not be used for clinical, regulatory,
operational or policy decisions.

For real research, replace these estimates with validated
environmental monitoring measurements, meteorological records,
authorized health information system data and official population
estimates.
"""

readme_path = os.path.join(
    OUTPUT_DIR,
    "README.txt"
)

with open(
    readme_path,
    "w",
    encoding="utf-8"
) as file:

    file.write(readme)

## ============================================================
## 10. FINAL VALIDATION
## ============================================================

print("\n============================================")
print("DATASET GENERATION COMPLETED")
print("============================================")

print("Output folder:", OUTPUT_DIR)

print("Total integrated records:", len(data))

print("Number of counties:", data["county"].nunique())

print(
    "Date range:",
    data["month"].min(),
    "to",
    data["month"].max()
)

print("\nGenerated files:")

for filename in os.listdir(OUTPUT_DIR):

    print(" -", filename)

print("\nMain dataset preview:")

print(data.head())

print("\nMissing values in main dataset:")

print(data.isnull().sum())

print("\nAll datasets saved successfully.")
