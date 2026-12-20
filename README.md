# Netflix Movies & TV Shows Analysis

1. Project Overview

The **Netflix Movies & TV Shows Analysis** project focuses on exploring and analysing Netflix's content catalogue to understand the distribution of Movies and TV Shows, content trends, genre preferences, country-wise availability, ratings, and duration.

The project uses Tableau to transform raw data into meaningful visual insights through an interactive dashboard. It helps users explore the Netflix catalogue, identify content patterns, and understand how the platform's content is distributed across different categories.

The main objective is to present complex dataset information in a clear and structured visual format that supports data-driven understanding.

2. Project Objectives

- Analyse the distribution of Movies and TV Shows available on Netflix.
- Identify content addition trends over different years.
- Explore the country-wise distribution of Netflix content.
- Identify the top 10 genres available on the platform.
- Understand the distribution of content ratings.
- Analyse movie durations and TV Show seasons.
- Provide interactive filtering to explore specific content.

3. Tools & Technologies

| Tool / Technology | Purpose |
|---|---|
| Tableau | Dashboard development and data visualization |
| Python | Data exploration and analysis |
| Pandas | Data manipulation and analysis |
| CSV | Dataset storage and handling |

4. Dashboard Features

The Tableau workbook contains an interactive dashboard supported by multiple worksheets.

Content Analysis
- Total Movies and TV Shows by year.
- Distribution of Movies and TV Shows.
- Content release-year analysis.
- Content addition-date analysis.

Country & Genre Analysis
- Country-wise distribution of Movies and TV Shows.
- Top 10 genres based on catalogue records.
- Genre-level content exploration.

Ratings & Duration Analysis
- Distribution of content ratings.
- Movie duration analysis.
- TV Show season details.
- Rating-wise content exploration.

Interactive Filters
- Type Filter:Explore Movies and TV Shows separately.
- Title Filter:Select and explore individual titles.

5. Dataset Description

The project dataset contains information about Netflix titles, including the following fields:

| Column | Description |
|---|---|
| show_id | Unique identifier for each title |
| type | Content type: Movie or TV Show |
| title | Name of the content |
| director | Director of the content |
| cast | Actors and performers |
| country | Country associated with the content |
| date_added | Date the content was added to Netflix |
| release_year | Original release year |
| rating | Content rating |
| duration | Movie runtime or TV Show seasons |
| listed_in | Genre or category |
| description | Short description of the content |

6. Project Workflow

1. Data Understanding:Reviewed the dataset structure and identified relevant columns.
2. Data Preparation:Organised the data fields required for analysis and visualization.
3. Data Exploration:Examined content types, release years, genres, ratings, countries, and durations.
4. Dashboard Development:Created Tableau worksheets to represent different analysis areas.
5. Dashboard Integration:Combined visualizations into a dashboard with interactive filters.
6. Documentation:Organised project objectives, methodology, data dictionary, and analysis documentation.

7. Repository Structure

```text
Netflix-Movies-TV-Shows-Analysis/
│
├── Analysis/
│   └── explore_netflix_data.py
│
├── Dataset/
│   └── netflix_titles_template.csv
│
├── Dashboard-Screenshots/
│   └── README.md
│
├── Documentation/
│   ├── project-objectives.md
│   ├── data-dictionary.md
│   ├── methodology.md
│   ├── analysis-and-insights.md
│   └── limitations-and-reproducibility.md
│
├── Tableau-Workbook/
│   └── Netflix_Analysis.twb
│
├── requirements.txt
├── .gitignore
└── README.md
```

8. Key Learning Outcomes

Through this project, I gained practical exposure to:

- Exploring and understanding structured datasets.
- Analysing categorical and time-based data.
- Developing interactive dashboards using Tableau.
- Creating meaningful data visualizations.
- Understanding data patterns across multiple dimensions.
- Organising analytical work and documenting project workflows.

9. Project Limitations

- The repository currently includes a dataset template containing column headers, not the complete original dataset.
- The Tableau workbook references an external CSV data source. The data source path must be updated when the actual dataset is available.
- Actual analytical results should be verified after reconnecting the original dataset.

10. Conclusion

This project demonstrates the use of data analytics and visualization techniques to explore Netflix's Movies and TV Shows catalogue. By combining data exploration with Tableau dashboard development, the project provides a structured way to understand content distribution, genres, ratings, countries, and release trends.

It highlights the importance of transforming raw data into clear visual information that can support better understanding and analytical decision-making.

---

Karthick M

Data Analytics | Tableau | Python | Pandas
