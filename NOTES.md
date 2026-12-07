# Bugs Fixed
- `normalize_city`: Added `.lower()` to handle case-insensitive aliases.
- `min_years`: Changed `nums[-1]` to `nums[0]` to correctly extract the minimum experience.
- `dedupe`: Used URL base path and case-insensitive keys to correctly identify duplicates.

# Implementation
- Implemented `search` function in `jobfeed/feed.py` with filtering and case-insensitive matching.
- Built a FastAPI server in `main.py` with `GET /jobs` endpoint supporting query parameters.
