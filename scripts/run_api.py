"""Start the FastAPI app."""

from __future__ import annotations

import uvicorn

if __name__ == "__main__":
    uvicorn.run("hiring_agent.api.main:app", host="0.0.0.0", port=8010, reload=True)

