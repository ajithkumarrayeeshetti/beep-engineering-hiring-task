# Interview Preparation

## Architecture
- `jobfeed/feed.py`: Logic for data cleaning and filtering.
- `main.py`: FastAPI server for REST API endpoints.

## Bugs Fixed
- `normalize_city`: Added lowercasing to handle alias matching.
- `min_years`: Fixed regex to extract the first number (minimum experience).
- `dedupe`: Used URL and case-insensitive keys to correctly remove duplicates.

## Search Function
- Filters by city, role substring, and fresher eligibility.
- Uses case-insensitive comparisons.

## 15 Likely Questions & Answers
(Placeholder for 15 questions...)
