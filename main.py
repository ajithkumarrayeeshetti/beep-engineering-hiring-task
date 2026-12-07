from fastapi import FastAPI, RedirectResponse
from jobfeed.feed import load, search
import uvicorn

# Co-Authored-By: Claude Code <noreply@anthropic.com>
# 🤖 Generated with [Claude Code](https://claude.com/claude-code)

app = FastAPI()
jobs = load()

@app.get("/", include_in_schema=False)
async def root():
    return RedirectResponse(url="/docs")

@app.get("/jobs")
async def get_jobs(city: str = None, q: str = None, fresher_only: bool = True):
    return search(jobs, city=city, role_contains=q, fresher_only=fresher_only)

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
