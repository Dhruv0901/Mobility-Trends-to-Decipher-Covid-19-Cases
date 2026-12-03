# Mobility Trends to Decipher COVID-19 Cases in Australia

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?logo=pandas&logoColor=white)
![Power BI](https://img.shields.io/badge/Power%20BI-F2C811?logo=powerbi&logoColor=black)
![Plotly](https://img.shields.io/badge/Plotly.js-3F4F75?logo=plotly&logoColor=white)
[![Live dashboard](https://img.shields.io/badge/Live%20dashboard-open-118DFF)](https://dhruv0901.github.io/Mobility-Trends-to-Decipher-Covid-19-Cases/)

How did Australians change where they went as COVID-19 waves arrived, and did staying home line up with fewer cases? This project joins **Google Community Mobility data** with **monthly COVID-19 case counts** for every Australian state and territory (Feb 2020 – Oct 2022), plus ABS overseas arrivals, and turns them into an interactive dashboard, first in Power BI and then on the web.

## Interactive dashboard

**[Open the live dashboard](https://dhruv0901.github.io/Mobility-Trends-to-Decipher-Covid-19-Cases/)**

A web version of my three-page Power BI report (`VIS_3.pbix`), with the same pages, layout, theme and visuals. Switch pages with the tabs, filter by year with the slicers, hover for exact values, and click a state on the first page to cross-highlight it. The screenshots below are taken straight from the Power BI report; click one to open that page in the live dashboard.

**HOD NT**: Northern Territory overview for the Head of Department

[![HOD NT page](docs/p1.png)](https://dhruv0901.github.io/Mobility-Trends-to-Decipher-Covid-19-Cases/#p1)

**Health Department**: mobility vs cases by month, Alice Springs and Darwin retail trends, KPIs

[![Health Department page](docs/p2.png)](https://dhruv0901.github.io/Mobility-Trends-to-Decipher-Covid-19-Cases/#p2)

**Department of Tourism and Sport (NSW)**: international arrivals vs cases, airport councils and residential mobility

[![Department of Tourism and Sport page](docs/p3.png)](https://dhruv0901.github.io/Mobility-Trends-to-Decipher-Covid-19-Cases/#p3)

## Key findings

- **Victoria changed its movement the most.** Across the whole period, Victorians made 23.8% fewer workplace visits and 50.5% fewer transit trips than the pre-pandemic baseline, the largest drops of any state, and spent the most extra time at home (+22% at the August 2020 peak).
- **The biggest case wave came after the lockdowns, not during them.** Australia recorded about 1.8 million cases in January 2022 alone, after mobility had largely recovered, which shows mobility explains the 2020–21 lockdown period far better than the Omicron era.
- **International travel almost stopped.** Short-term visitor arrivals fell from 685,410 in February 2020 to 2,250 in April 2020 (a 99.7% drop) and were still around half of pre-pandemic levels by September 2022.
- **The Northern Territory barely slowed down.** It is the only region where both workplace and retail visits averaged *above* baseline.

## Project structure

| File | What it is |
|---|---|
| `covid_cases_merge.py` | Merges daily state-level mobility data with monthly COVID-19 case counts |
| `covid_cases_filter_regions.py` | Filters the council-level mobility report for regional analysis |
| `AU_Mobility_Report_with_COVID_Cases.xlsx` | State-level mobility joined with case counts |
| `Filtered_AU_Mobility_Report.xlsx` | Council-level mobility data |
| `Residence returning home international.xlsx` | Residents returning from overseas (NSW, VIC, QLD) with cases |
| `Vistors short term.xlsx` | Short-term visitor arrivals to Australia with cases |
| `VIS_3.pbix` | Original Power BI dashboard |
| `docs/` | The interactive web version of the Power BI report, served by GitHub Pages |

## Tools and technologies

- **Python & Pandas** for cleaning, filtering and merging the datasets
- **Excel** for storage and pivot-based checks
- **Power BI** for the original multi-page report
- **Plotly.js & GitHub Pages** for the public interactive dashboard

## Data sources

- [Google COVID-19 Community Mobility Reports](https://www.google.com/covid19/mobility/) (Australia)
- Australian COVID-19 case counts by state and territory
- [Australian Bureau of Statistics: Overseas Arrivals and Departures](https://www.abs.gov.au/statistics/industry/tourism-and-transport/overseas-arrivals-and-departures-australia)
