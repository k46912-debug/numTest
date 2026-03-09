import os
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from app.routes import api, web

app = FastAPI(title="Number Monitor MVP")

# 掛載靜態檔案
# 確保目錄存在
os.makedirs("app/static/css", exist_ok=True)
os.makedirs("app/static/js", exist_ok=True)
app.mount("/static", StaticFiles(directory="app/static"), name="static")

# 註冊路由
app.include_router(web.router)
app.include_router(api.router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
