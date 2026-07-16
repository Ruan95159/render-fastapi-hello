# FastAPI Hello API (部署至 Render)

這是一個使用 FastAPI 實作的簡單 API，已配置好可直接部署至 [Render](https://render.com/)。

## 專案結構

- `main.py`: FastAPI 主要程式碼，包含根路徑 `/` 的 Hello API。
- `requirements.txt`: 專案所需的套件依賴。
- `render.yaml`: Render Blueprint 的設定檔，可自動配置服務。
- `.gitignore`: 排除不需要提交到 Git 的檔案。

---

## 本地開發與測試

### 1. 建立虛擬環境並安裝依賴

```bash
# 建立虛擬環境
python -m venv venv

# 啟用虛擬環境 (Windows)
.\venv\Scripts\activate

# 啟用虛擬環境 (macOS/Linux)
source venv/bin/activate

# 安裝套件
pip install -r requirements.txt
```

### 2. 啟動本地開發伺服器

```bash
uvicorn main:app --reload
```

啟動後，您可以在瀏覽器開啟：
- API 首頁: [http://127.0.0.1:8000/](http://127.0.0.1:8000/) （將回傳 `{"message": "Hello"}`）
- 自動產生的 API 文件 (Swagger UI): [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

---

## 部署至 Render

### 方法一：使用 Blueprint (推薦)

1. 將本專案的所有檔案上傳至您的 GitHub / GitLab 儲存庫。
2. 登入 [Render Dashboard](https://dashboard.render.com/)。
3. 點選 **Blueprints** -> **New Blueprint Instance**。
4. 選擇您上傳的專案儲存庫。
5. Render 會自動讀取 `render.yaml`，您只需確認服務名稱並點選 **Apply**，即可完成部署！

### 方法二：手動在 Render 建立 Web Service

1. 將本專案的所有檔案上傳至您的 GitHub / GitLab 儲存庫。
2. 登入 [Render Dashboard](https://dashboard.render.com/)，點選 **New +** -> **Web Service**。
3. 連結您的 GitHub / GitLab 帳戶，並選擇該專案的儲存庫。
4. 設定服務資訊：
   - **Language**: `Python`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn main:app --host 0.0.0.0 --port $PORT`
5. 點選 **Deploy Web Service** 即可。
