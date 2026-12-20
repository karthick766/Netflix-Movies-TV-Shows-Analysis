# Data Dictionary

The following field names and types are taken from the data-source metadata embedded in the supplied Tableau workbook.

| Field | Workbook data type | Description |
|---|---|---|
| `show_id` | Integer | Identifier assigned to a catalogue record. |
| `type` | String | Content type, such as Movie or TV Show. |
| `title` | String | Title of the movie or TV show. |
| `director` | String | Director information. |
| `cast` | String | Cast information. |
| `country` | String | Country or countries associated with the title. |
| `date_added` | Date | Date the title was added to the catalogue; workbook parse format is `MMMM dd, yyyy`. |
| `release_year` | Integer | Original release year. |
| `rating` | String | Content rating classification. |
| `duration` | String | Duration information, such as minutes or seasons. |
| `listed_in` | String | Genre/category labels. |
| `description` | String | Text description of the title. |

## Notes
- The workbook metadata marks the source fields as potentially containing null values.
- `country`, `cast` and `listed_in` may contain multiple values in one text field; treat them carefully if splitting or counting categories.
- `duration` contains mixed units for movies and TV shows, so it should not be treated as one numeric measure without parsing.
- The original CSV was not included with the uploaded workbook. Confirm field formats against the actual CSV before analysis.
