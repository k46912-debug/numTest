# Number Monitor MVP

這是一個使用 FastAPI 建立的簡單數字監控系統，可以提交數字並在後台即時查看狀態（正常/危險）。

## 功能特點
- **前台：** 簡單的數字提交表單。
- **後台：** 即時監控最新數值與狀態，並顯示歷史紀錄。
- **即時性：** 後台每 3 秒自動輪詢 API 更新資料。
- **安全性：** 後台路徑 `/admin` 使用 HTTP Basic Auth 保護。
- **自動化：** 當數值 >= 55 時自動標記為「危險」並以紅色醒目顯示。

## 技術棧
- **後端：** Python / FastAPI
- **資料庫：** Supabase
- **前端：** HTML / CSS / Vanilla JavaScript / Jinja2
- **部署：** Render

## 本機開發環境設定

1. **複製 `.env.example` 為 `.env`：**
   ```bash
   cp .env.example .env
   ```
2. **填寫 Supabase 資訊：** 前往 Supabase 專案設定獲取 URL 與 Anon Key。
3. **安裝依賴：**
   ```bash
   pip install -r requirements.txt
   ```
4. **啟動伺服器：**
   ```bash
   python app/main.py
   ```
   或使用 uvicorn:
   ```bash
   uvicorn app.main:app --reload
   ```

## Supabase 資料庫建立方法
登入 Supabase SQL Editor，執行專案根目錄下的 `supabase_setup.sql` 內容來建立 `number_logs` 資料表。

## Render 部署步驟
1. 將程式碼推送到 GitHub/GitLab。
2. 在 Render 建立一個新的 **Web Service**。
3. 設定 Runtime 為 `Python`。
4. 設定 Build Command：`pip install -r requirements.txt`。
5. 設定 Start Command：`uvicorn app.main:app --host 0.0.0.0 --port $PORT`。
6. 在 **Environment Variables** 中新增：
   - `SUPABASE_URL`
   - `SUPABASE_KEY`
   - `ADMIN_USERNAME`
   - `ADMIN_PASSWORD`
