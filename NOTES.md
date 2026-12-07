### What Broke
- `min_years` used max experience (`nums[-1]`), excluding valid freshers.
- City normalization and deduplication were case-sensitive, keeping duplicate jobs.

### What Changed
- Fixed `min_years` to use `nums[0]`, normalized city string comparisons to lower-case.
- Added newest-first date sorting by `posted_on` in `search()`.
- Added `/jobs` FastAPI endpoint and regression tests for sorting and API.

### What Was Thrown Away
- Stripped URL tracking parameters during deduplication.