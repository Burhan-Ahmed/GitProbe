# 🌡️ Heat Impact

## Quantifying the Relationship Between Urban Temperature, Community Vulnerability, and Retail Activity Across U.S. Cities

> **Data Analysis & Correlation Track**

Heat Impact is a data analytics project that investigates how urban temperature relates to **people, communities, and business activity** across U.S. cities.

The project uses **FortyGuard's temperature and heatmap intelligence as the core data source**, combining it with socioeconomic, demographic, and retail/business datasets to identify measurable relationships between heat exposure and real-world outcomes.

Rather than simply asking **"Where is it hot?"**, Heat Impact asks:

> **"Who is exposed to higher temperatures, and how does urban heat relate to economic activity?"**

---

# 🎯 Problem Statement

Extreme urban temperatures can affect more than the physical environment.

Heat can influence:

- Community vulnerability
- Energy demand
- Human activity
- Retail activity
- Business operations
- Infrastructure
- Urban planning

However, temperature alone does not explain the complete impact.

Heat Impact combines temperature observations with external datasets to investigate whether measurable relationships exist between **urban heat, socioeconomic conditions, and retail activity**.

---

# 🔎 Core Research Questions

The project focuses on three main questions.

### 1. Where is urban heat concentrated?

Using FortyGuard's spatial temperature data:

- Which cities experience higher temperatures?
- How much does temperature vary within a city?
- Which areas have the highest and lowest temperatures?
- How does temperature change across different dates?

### 2. Who is exposed?

We investigate relationships between temperature and socioeconomic characteristics such as:

- Population
- Population density
- Income
- Poverty
- Housing characteristics
- Other available vulnerability indicators

### 3. How does heat relate to business activity?

We investigate whether temperature is associated with changes in:

- Retail activity
- Sales
- Foot traffic
- Other available business indicators

The goal is not to claim causation, but to identify statistically meaningful **associations and patterns**.

---

### Heat Intelligence API

Completed Heat Intelligence activities provide endpoint-specific intelligence reports through a temporary PDF download link.

The project retrieves the report, extracts relevant analytical information, and incorporates it into the broader analytics workflow where applicable.

# 📈 Analytical Methodology

## 1. Exploratory Data Analysis

The first stage examines:

- Temperature distributions
- Geographic patterns
- Outliers
- Missing values
- Temporal variation
- City-level differences

---

# 📊 Dashboard

The final analytical results will be presented through an interactive dashboard designed to answer two key questions:

1. **Where is heat risk highest across the U.S.?**
2. **Why is a particular city experiencing higher heat risk?**

---

## Dashboard Page 1 — 🇺🇸 U.S. Heat Risk Overview

### Purpose

Provide an immediate overview of **heat risk across U.S. cities** and identify locations with the highest exposure.

### 🎯 Key Performance Indicators

| KPI                         | Variable / Calculation                   |
| --------------------------- | ---------------------------------------- |
| 🏙️ Cities Analyzed          | `COUNT(city)`                            |
| 🌡️ Average Temperature      | `AVG(temperature_celsius)`               |
| 🔥 Hottest City             | `MAX(temperature_celsius)`               |
| ⚠️ Highest Heat Index       | `MAX(heat_index)`                        |
| 🏙️ Highest UHI              | `MAX(uhi_intensity)`                     |
| 📈 Avg. Temperature Anomaly | `AVG(temperature_deviation_from_normal)` |

> **Design principle:** Avoid overcrowding the dashboard with KPIs. These six provide a concise summary of the overall heat-risk situation.

### 🗺️ Main Visual — U.S. Heat Risk Map

An interactive U.S. map showing heat risk by city.

**Mapping:**

- **Location:** `city`
- **Latitude:** `latitude`
- **Longitude:** `longitude`
- **Size:** `population`
- **Color:** `heat_risk_score`

This allows users to quickly understand:

> **Where is the heat, and how many people are potentially exposed?**

### 🏆 City Heat-Risk Ranking

| Rank | City      | Temp | Heat Index |   UHI | Anomaly | 2050 Warming |
| ---: | --------- | ---: | ---------: | ----: | ------: | -----------: |
|    1 | Phoenix   | 44°C |       47°C | 5.8°C |  +5.2°C |       +3.1°C |
|    2 | Las Vegas |  ... |        ... |   ... |     ... |          ... |
|    3 | ...       |  ... |        ... |   ... |     ... |          ... |
