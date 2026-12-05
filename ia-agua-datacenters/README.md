# AI and water: European data centres in water-stressed basins

**How many European data centres sit in basins with high or extremely high water stress, and how does that risk change by 2050?**

Data centres, and the AI workloads they run, need cooling, and many cooling systems use water. This project maps 1,120 data centre sites across 30 European countries against water stress (WRI Aqueduct 4.0) and observed heat (ERA5-Land) to see where water scarcity and cooling demand overlap, today and under future climate scenarios.

![Baseline water stress by sub-basin (WRI Aqueduct 4.0)](figures/aqueduct_baseline_water_stress.png)

<!-- TODO: add a screenshot of the dashboard here, e.g. figures/dashboard.png -->

---

## Short answer

- **Today, about 1 in 3 European data centre sites (31%, 349 of 1,120) is in a basin with high or extremely high water stress** (more than 40% of available water already used).
- **By 2050, that rises to between 37% and 42%** (roughly 4 in 10) under all three Aqueduct climate and socioeconomic scenarios.
- **Data centre sites have warmed:** on average they had **47% more days above 30 °C** per year in 2021–2025 than in 1991–2020, and **83%** of sites saw an increase.

---

## Key findings

### 1. Water stress is not only a southern European problem

Share of data centre sites in high or extremely high water stress (Aqueduct category ≥ 3), for countries with at least 10 sites:

| Country | Sites | Today | 2050 (range across scenarios) |
|---|---|---|---|
| Belgium | 32 | 87.5% | 87.5–90.6% |
| Portugal | 12 | 83.3% | 83.3% |
| Spain | 34 | 67.6% | 79.4–94.1% |
| United Kingdom | 206 | 57.3% | 57.3–62.1% |
| Germany | 174 | 42.0% | 46.0–60.3% |
| Italy | 51 | 35.3% | 41.2–52.9% |
| France | 269 | 18.2% | 32.0–37.9% |
| Netherlands | 76 | 11.8% | 11.8% |
| Ireland, Switzerland, Denmark, Austria, Czechia, Croatia, Norway | – | 0% | 0% |

The largest increases by 2050 are in big markets: **France** roughly doubles, and **Germany** and **Italy** rise by up to 18 percentage points.

### 2. Two ways to read the risk: intensity and scale

- **Intensity:** the sites with the highest individual risk are in **southern and central Spain** (Murcia, Andalusia, Madrid), where extreme water stress meets the hottest summers.
- **Scale:** most of the sites at risk are in large northern hubs. **London** is the biggest hub in a high-stress basin, with **118 sites, about 10% of all sites in the study**. The **Lille–Belgium (Scheldt) basin** already uses more water than it renews (water stress ratio 1.73) and **Frankfurt** is in high stress. **Amsterdam** and **Dublin**, two of Europe's largest hubs, are in low-stress basins.

### 3. In the Mediterranean, water scarcity and heat rise together

The hubs whose water stress worsens most between 2030 and 2050 (business as usual) are also the ones that have warmed most:

| Hub | Water stress 2030 → 2050 (BAU) | Recent change in hot days per year |
|---|---|---|
| Madrid / Alcalá | 3.33 → 4.83 (+45%) | +10.4 |
| Athens | 1.22 → 1.42 (+16%) | +13.7 |
| Southern France | 0.55 → 0.66 (+20%) | +14.5 |
| Marseille | 0.57 → 0.64 (+12%) | +15.8 |
| London | 0.65 → 0.66 (+2%) | +1.1 |

In northern hubs like London, the risk is already high but largely stable under business as usual.

### 4. Water stress and heat are independent risks

Across European data centre sites, the three water stress components are almost perfectly correlated with each other (Spearman 0.97–0.99), while heat is essentially uncorrelated with water stress (0.04–0.09). London has high water stress but few hot days; Budapest is the reverse.

### 5. The risk ranking is robust

The sites in **Murcia, Andalusia and the core of the Madrid hub** (8 sites) are in the top 10 of the risk index under **every one of 500 random weightings**. Across those weightings, the median Spearman correlation with the base ranking is **0.98** (interquartile range 0.97–0.99).

### 6. Bonus question: are new data centres going to more water-stressed places?

Among the 42 planned or under-construction sites in OpenStreetMap, **57% are in high or extremely high water stress, versus 30% of existing sites** (69% vs 36% by 2050, business as usual). New sites also tend to be in cooler places (median 1.8 vs 5.6 hot days per year).

The difference is statistically significant (Mann-Whitney p = 0.006, rank-biserial r = 0.25), **but it is driven by the UK**: all 15 new UK sites are in high-stress basins, mostly around London. **Excluding the UK, there is no significant difference** (p = 0.30, r = 0.12).

New capacity appears to **follow existing hubs rather than water availability**, and Europe's largest hub, London, sits in a water-stressed basin. Because OSM's mapping of construction projects is uneven across countries, this result is indicative.

---

## Data sources

| Source | What it provides | Access and licence |
|---|---|---|
| [OpenStreetMap](https://www.openstreetmap.org) via the [Overpass API](https://overpass-api.de) | Location, footprint, operator and status of data centres | © OpenStreetMap contributors, [ODbL](https://opendatacommons.org/licenses/odbl/) |
| [WRI Aqueduct 4.0](https://www.wri.org/data/aqueduct-global-maps-40-data) | Baseline annual and monthly water stress, and projections for 2030 and 2050 under three scenarios, by sub-basin (HydroBASINS level 6) | Free download after registration, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| [ERA5-Land daily aggregates](https://developers.google.com/earth-engine/datasets/catalog/ECMWF_ERA5_LAND_DAILY_AGGR) via Google Earth Engine | Daily maximum 2 m temperature, 0.1° grid (~9 km), 1991–2025 | Copernicus Climate Change Service; Earth Engine non-commercial project |

**Aqueduct scenarios used**

| Code | Scenario | Socioeconomic pathway | Emissions pathway |
|---|---|---|---|
| `opt` | Optimistic | SSP1 (sustainability) | RCP 2.6 |
| `bau` | Business as usual | SSP3 (regional rivalry) | RCP 7.0 |
| `pes` | Pessimistic | SSP5 (fossil-fuelled development) | RCP 8.5 |

The Aqueduct data dictionary describes `bau` as "ssp2 rcp70" in one example but as SSP3-RCP7.0 in its scenario table; this project uses the scenario table.

---

## Methodology

The analysis runs as seven notebooks, in order. All parameters (countries, thresholds, weights) live in [`config.yaml`](config.yaml).

| Step | Notebook | What it does | Output |
|---|---|---|---|
| 0 | `00_setup.ipynb` | Checks the environment and the config | – |
| 1 | `01_osm.ipynb` | Downloads data centres for 30 countries from the Overpass API, classifies status, filters small polygons, merges nearby buildings into sites | `data/interim/osm_datacenters.parquet` |
| 2 | `02_aqueduct.ipynb` | Loads water stress columns for European sub-basins, computes the summer peak, handles special codes | `data/interim/aqueduct_europe.parquet` |
| 3 | `03_join.ipynb` | Assigns each site to the sub-basin it sits in | `data/processed/datacenters_basins.parquet` |
| 4 | `04_era5.ipynb` | Counts days above 30 °C per year at each site in Google Earth Engine | `data/processed/datacenters_heat.parquet` |
| 5 | `05_risk_index.ipynb` | Builds the risk index and tests its sensitivity to the weights | `data/processed/datacenters_risk.parquet` |
| 6 | `06_findings.ipynb` | Answers the questions with SQL in DuckDB | – |

### Step 1: data centre sites (OpenStreetMap)

- **Tags queried:** `telecom=data_center`, `building=data_center`, `industrial=data_centre`, plus the lifecycle tags `construction:telecom`, `construction` and `proposed:telecom`.
- **Status:** `planned` if tagged as proposed; `under_construction` if tagged as construction (including `landuse=construction` and `building=construction`); otherwise `existing`. The construction rule was extended after manually checking the largest polygons (for example, a planned Google site in Otanmäki, Finland, was tagged only with `landuse=construction`).
- **Minimum size:** polygons smaller than **100 m²** were removed (52 of 1,808 elements, 3.6% of polygons). These are network cabinets and telecom shelters, not data centres. Points (no footprint) were kept.
- **Sites:** elements **within 200 m of each other and with the same status** were merged into one site (1,756 elements → 1,124 sites). In dense hubs this merges facilities of different operators, so a site is a **location**, not a company; all operators are kept in the `operators` column. Keeping status separate preserves expansions next to existing campuses.

### Step 2: water stress (Aqueduct 4.0)

- **Indicator:** baseline water stress (`bws`), the ratio of water withdrawals to available renewable surface and groundwater supply.
- **Components:** annual baseline (`bws_raw`), summer peak (maximum of June, July and August, `bws_summer_raw`) and future annual projections for 2030 and 2050 under the three scenarios (`{scenario}{year}_ws_x_*`).
- **One row per sub-basin:** the baseline layer splits basins by administrative region and aquifer, but water stress was verified to be identical for all pieces of the same basin (0 exceptions), so the 1,269 European sub-basins were kept as the unit.
- **Special codes:** `-9999` ("No data", 31 basins) was set to missing. "Arid and low water use" (21 basins, score 5) is flagged separately. None of these basins contain data centre sites in scope.

### Step 3: spatial join

Each site's centroid was matched to the sub-basin that contains it (1,120 of 1,124). Sites outside every basin could be matched to the nearest basin within 5 km; none qualified. The **4 unmatched sites are in overseas territories** (Canary Islands, Curaçao, Svalbard, Mayotte), outside the European study area, and were **excluded**.

### Step 4: heat (ERA5-Land)

- Daily maximum 2 m temperature from `ECMWF/ERA5_LAND/DAILY_AGGR`, computed server-side in Google Earth Engine.
- **Hot day** = daily maximum above **30 °C**, counted in **May–September** (days above the threshold practically never occur in other months in Europe).
- **Indicators:** mean hot days per year in **1991–2020** (climate normal) and **2021–2025** (recent), and the change between them.
- **Coastal sites** whose grid cell has no land data were given the mean of land cells within 10 km.
- The Copernicus Climate Data Store was tried first, but its daily statistics are computed on request and queued one at a time, so 175 monthly downloads would have taken weeks; Earth Engine returns the same ERA5-Land data in minutes.

### Step 5: risk index

| Component | Column | Weight |
|---|---|---|
| Current water stress | `bws_raw` | 0.3 |
| Summer peak water stress | `bws_summer_raw` | 0.2 |
| Water stress in 2050 (BAU) | `bau50_ws_x_r` | 0.3 |
| Heat (days > 30 °C, 2021–2025) | `hot_days_recent` | 0.2 |

1. **Raw values** are used instead of Aqueduct's 0–5 scores, because scores are capped at 5 and cannot rank sites within the "extremely high" category.
2. Each component is converted to a **percentile** (0–1) across all sites, so water stress and heat can be combined.
3. The index is the **weighted sum** of the percentiles (0–1); `risk_rank` 1 is the highest risk. Sites in the same basin and the same ERA5 grid cell have identical inputs and share a rank.

Because the three water components are almost perfectly correlated, the index is effectively **80% water stress and 20% heat**.

**Sensitivity analysis**

- Varying the heat weight from 0 to 1: the ranking is stable (Spearman ≥ 0.94 with the base ranking) for any heat weight up to 0.4, and changes substantially only when heat is weighted as much as or more than water stress, which would answer a different question.
- 500 random weightings (Dirichlet): median Spearman 0.984 (IQR 0.967–0.994). The share of weightings in which each site is in the top 10 is stored in `top10_share`.

### Step 6: findings

Shares of sites in high or extremely high water stress use **Aqueduct categories** directly (category ≥ 3, more than 40% of available water used), not the risk index. Hubs are defined as sub-basins with at least 5 sites. The bonus question uses a two-sided Mann-Whitney U test with the rank-biserial correlation as effect size.

---

## Scope and decisions

- **Countries:** EU-27 + United Kingdom, Norway and Switzerland (30 countries), bounding box 34–72° N, 25° W–45° E.
- **Unit of analysis:** a data centre **site** (facilities within 200 m), not a company or a building. Results count sites, not capacity.
- **Minimum footprint:** 100 m².
- **Excluded:** 4 sites in overseas territories (Canary Islands, Curaçao, Svalbard, Mayotte).
- **Water stress threshold:** "high or extremely high" = Aqueduct category ≥ 3.
- **Heat threshold:** 30 °C, May–September.
- **Comparisons over time:** baseline and future Aqueduct data use slightly different methods, so changes are read mainly **2030 vs 2050 within the same scenario** and **across scenarios**.
- **Scenarios are reported as a range**, never a single "most likely" value.

---

## Limitations

- **Exposure is not consumption.** Aqueduct measures stress in the basin, not how much water each data centre uses.
- **Cooling technology is unknown.** Air cooling, evaporative cooling, recycled water or closed loops change the water impact a lot, and OSM does not record it.
- **OSM coverage is uneven.** Small and enterprise data centres may be missing, and some countries are mapped in more detail than others. <!-- TODO: add your validation numbers, e.g. "OSM has about 90% of the data centres listed on datacentermap.com for DE, NL, IE and PT" and "a random check of 20 sites found 18/20 correct" -->
- **Sites, not capacity.** A small server room and a hyperscale campus each count as one site. `area_m2` mixes building footprints and whole campus plots, so it is only a rough indication of size.
- **Sub-basin scale.** Aqueduct works at the sub-basin level (HydroBASINS level 6), not at the facility.
- **Very high water stress ratios** (for example, above 3 in Madrid) reflect basins that rely on groundwater or inter-basin transfers and are sensitive to the hydrological model. Read them as "extremely high", not as exact values.
- **Heat is observed, not projected.** ERA5-Land shows warming up to 2025; the future part of the analysis comes from Aqueduct. The recent period (2021–2025) is only five years, so year-to-year variability matters; a few sites show small decreases.
- **No urban heat island.** ERA5-Land cells are about 9 km wide, so temperatures inside cities may be slightly higher.
- **Construction projects in OSM** depend on volunteers tagging them, which may over-represent some countries (notably the UK) in the bonus question.

---

## How to reproduce

1. **Environment**
   ```bash
   conda env create -f environment.yml
   conda activate ia-agua
   ```
2. **Aqueduct 4.0** (manual download): register at the [WRI Aqueduct data page](https://www.wri.org/data/aqueduct-global-maps-40-data), download the dataset and unzip it into `data/raw/aqueduct/`.
3. **Google Earth Engine**: create a non-commercial Earth Engine project, put its ID in `config.yaml` (`era5: gee_project`), and authenticate once:
   ```bash
   earthengine authenticate
   ```
4. **Run the notebooks** in `notebooks/` in order (`00` → `06`). The OpenStreetMap download in `01_osm.ipynb` caches each country in `data/raw/osm/`, so it can be resumed.
5. **Dashboard**
   ```bash
   streamlit run app/streamlit_app.py
   ```

The `data/` folder is not versioned; everything in it is rebuilt by the notebooks.

---

## Project structure

```
ia-agua-datacenters/
├── config.yaml              all parameters and decisions
├── environment.yml          conda environment
├── notebooks/
│   ├── 00_setup.ipynb
│   ├── 01_osm.ipynb
│   ├── 02_aqueduct.ipynb
│   ├── 03_join.ipynb
│   ├── 04_era5.ipynb
│   ├── 05_risk_index.ipynb
│   └── 06_findings.ipynb
├── app/
│   └── streamlit_app.py     interactive dashboard
├── figures/                 maps and charts
└── data/                    not versioned
    ├── raw/                 downloads as received
    ├── interim/             each source cleaned
    └── processed/           joined tables used by the dashboard
```

---

## References

- Kuzma, S., M.F.P. Bierkens, S. Lakshman, T. Luo, L. Saccoccia, E.H. Sutanudjaja and R. Van Beek. 2023. *Aqueduct 4.0: Updated decision-relevant global water risk indicators.* Technical Note. Washington, DC: World Resources Institute. https://doi.org/10.46830/writn.23.00061
- Muñoz-Sabater, J. et al. 2021. ERA5-Land: a state-of-the-art global reanalysis dataset for land applications. *Earth System Science Data* 13, 4349–4383. https://doi.org/10.5194/essd-13-4349-2021
- OpenStreetMap contributors. Data available under the Open Database Licence.

Contains modified Copernicus Climate Change Service information (1991–2025).

---

*Part of the [Sustainability](../) portfolio of AI, machine learning and data science projects.*
