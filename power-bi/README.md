# UAE population trends

![Reference preview based on the underlying data](preview.png)

This one-page Power BI report follows UAE population from 2010 to 2024. It shows the latest population, its growth from the prior calendar year, and both series over time. The year slicer changes the observations in scope. The growth measure compares each year with its prior calendar year even when the slicer excludes that prior year.

- The 2024 population estimate was **10,986,400**, up **4.8%** from 2023.
- The series fell approximately **0.5%** in 2020 and increased in each subsequent reported year through 2024.

## Open the report

Open [UAE.pbip](UAE.pbip) in a current version of Power BI Desktop, with the surrounding folders intact. Enable Power BI Project (PBIP) and enhanced report format (PBIR) preview features if your version requires them. Use **Home → Refresh** to load the embedded snapshot on first open. The reference preview was generated from the data and shows the intended metrics and trends.

## Data and calculations

The source is [World Bank World Development Indicators, Population, total](https://data.worldbank.org/indicator/SP.POP.TOTL?locations=AE). The [API response](https://api.worldbank.org/v2/country/ARE/indicator/SP.POP.TOTL?date=2010:2024&format=json) was retrieved on December 11, 2026. [population.csv](population.csv) exposes the 15 source observations for review. The Power Query import embeds the same typed values, so opening and refreshing the project has no local file path or live API dependency.

The DAX cards use the latest year in the current filter context. Annual growth is current-year residents divided by previous-year residents minus one. Growth is blank in 2010 because the snapshot begins in 2010. The World Bank may revise historical estimates.
