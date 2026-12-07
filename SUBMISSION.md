# Submission Details
- **Track:** Backend Engineering
- **GitHub:** https://github.com/ajithkumarrayeeshetti/beep-engineering-hiring-task
- **Live Deployment:** https://beep-engineering-backend.onrender.com
- **Original test failures:**
  - `test_city_aliases_ignore_case` (AssertionError)
  - `test_min_years_takes_the_lowest_number` (AssertionError)
  - `test_dedupe_ignores_case_and_tracking_params` (AssertionError)
- **Final test status:** All 12 tests passed.
- **Changes:** Fixed 3 bugs in `feed.py` (case-insensitive city/dedupe, min experience extraction), implemented `search` function, added FastAPI REST API with root redirect to `/docs`, and added API tests.
