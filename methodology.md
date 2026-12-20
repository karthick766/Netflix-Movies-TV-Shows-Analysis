# Methodology

## 1. Data source
The Tableau workbook references a CSV file named `data set ( project ).csv`. The workbook metadata lists 12 fields. The source CSV itself was not present in the upload.

## 2. Workbook inspection
The supplied `.twb` XML was inspected to identify:
- The data-source connection reference.
- Field names and declared data types.
- Dashboard and worksheet names.
- Worksheet titles and referenced dimensions/measures.

## 3. Visual analysis represented in the workbook
The worksheets indicate views for:
- Movies and TV Shows by year.
- Content by country.
- Top 10 genres.
- Movies versus TV Shows distribution.
- Content rating.
- Description, release year, date added, duration, rating and genre details.

## 4. Reproduction workflow
1. Obtain the matching CSV.
2. Reconnect it to the Tableau workbook.
3. Validate field names and data types.
4. Check each worksheet and dashboard filter.
5. Save a `.twbx` packaged workbook.
6. Capture screenshots from the working dashboard.

## 5. Analysis integrity
No numeric findings are stated in this documentation because the underlying CSV was not supplied. Add measured results only after running the workbook or the accompanying Python script against the correct dataset.
