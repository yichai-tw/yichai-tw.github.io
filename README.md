<p align="center">
  <a href="https://yichai-tw.github.io/">
    <img src="assets/images/yichai-petshop-logo.png" alt="宜加寵物生活館 Logo" width="180">
  </a>
</p>

<h1 align="center">宜加寵物生活館官方網站</h1>

<p align="center">
  <a href="https://yichai-tw.github.io/"><img src="https://img.shields.io/website?url=https%3A%2F%2Fyichai-tw.github.io%2F&label=%E7%B6%B2%E7%AB%99" alt="網站狀態"></a>
  <img src="https://img.shields.io/github/last-commit/yichai-tw/yichai-tw.github.io?label=%E6%9C%80%E5%BE%8C%E6%9B%B4%E6%96%B0" alt="最後更新">
  <img src="https://img.shields.io/badge/GitHub%20Pages-222222?logo=githubpages&logoColor=white" alt="GitHub Pages">
  <img src="https://img.shields.io/badge/JavaScript-F7DF1E?logo=javascript&logoColor=black" alt="JavaScript">
  <img src="https://img.shields.io/badge/Tailwind%20CSS-06B6D4?logo=tailwindcss&logoColor=white" alt="Tailwind CSS">
  <img src="https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white" alt="Python 3.11 以上">
</p>

宜加寵物生活館是 1999 年成立的新北市寵物用品連鎖店。這個專案是它的官方網站，提供門市查詢、最新消息、毛孩健康小幫手與線上諮詢表單。

網站是純靜態頁面，由 GitHub Pages 代管，不需要後端，前端也沒有打包步驟。門市、品牌、公告與健康指引都存成 JSON，更新內容多半只要改資料檔，再執行對應的 Python 腳本。

## 主要功能

| 頁面 | 功能 |
| :--- | :--- |
| [首頁](index.html) | 品牌介紹、最新公告、合作品牌跑馬燈、最近門市與常見問題 |
| [門市據點](stores.html) | 依使用者位置由近到遠排序，可篩選城市、營業中與美容服務，並附地圖及完整門市表 |
| [最新消息](news.html) | 分類篩選、置頂與 Markdown 內文，可用 `news.html#news-<id>` 直接連到單則公告 |
| [毛孩健康小幫手](health-report.html) | 換算貓、狗、兔、倉鼠的人類年齡，估算熱量、乾糧與飲水區間，並產生可分享的 PNG 報告 |
| [聯絡我們](contact.html) | 表單驗證後以 EmailJS 寄信，不需自架後端 |

毛孩健康小幫手是趣味參考工具，不能取代獸醫診斷。

## 快速開始

頁面會以 `fetch` 讀取 JSON 與共用元件，直接雙擊開啟 HTML 會載入失敗，請在專案根目錄啟動 HTTP 伺服器：

```bash
git clone https://github.com/yichai-tw/yichai-tw.github.io.git
cd yichai-tw.github.io
python -m http.server
```

接著開啟 <http://localhost:8000/>。只瀏覽或修改頁面時，不必安裝任何套件。

要執行資料與圖片腳本，請另外建立虛擬環境並安裝相依套件。[requirements.txt](requirements.txt) 鎖定的版本需要 Python 3.11 以上。以 Windows PowerShell 為例：

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## 運作方式

同一份資料有兩種用途：瀏覽器在執行時讀取 JSON，產生互動畫面；`build_seo.py` 則事先把資料寫進 HTML，讓不執行 JavaScript 的搜尋引擎與 AI 爬蟲也讀得到。

```mermaid
flowchart LR
    CSV["門市 CSV"] -->|csv_to_json.py| STORES["門市 JSON"]
    STORES --> DATA["網站資料<br>門市、品牌、公告"]
    BRANDS["brand_logos.json"] --> DATA
    NEWS["news.json"] --> DATA
    DATA -->|瀏覽器 fetch| UI["互動畫面"]
    DATA -->|build_seo.py| STATIC["靜態 HTML 區塊<br>JSON-LD、llms.txt"]
    STATIC --> BOT["搜尋引擎與 AI 爬蟲"]
```

毛孩健康小幫手的計算與繪圖都在瀏覽器內完成。表單內容只存在該瀏覽器的 `localStorage`，24 小時後失效。

```mermaid
flowchart TD
    A["選擇寵物種類"] --> B["填寫年齡、體重與健康狀況"]
    B --> C{"表單驗證"}
    C -->|未通過| B
    C -->|通過| D["health-calculator.js<br>依健康指引計算"]
    D --> E["health-report-generator.js<br>以 Canvas 繪製 1080×1440 報告"]
    E --> F{"瀏覽器支援分享檔案？"}
    F -->|是| G["開啟系統分享選單"]
    F -->|否| H["改為下載 PNG"]
```

## 更新網站內容

以下指令都在專案根目錄執行。

### 門市

1. 編輯 [mapping/PetStores_BranchInfo.csv](mapping/PetStores_BranchInfo.csv)。歇業門市請填 `last_business_day`；臨時停業請填 `temporary_closed` 與 `temporary_closure_note`。
2. 轉成 JSON，並更新靜態內容：

   ```bash
   python mapping/csv_to_json.py
   python scripts/build_seo.py
   ```

3. 用 `git diff` 確認 JSON 的變動符合預期。轉檔會以 CSV 覆寫整份門市資料，只改過 JSON 的內容會遺失。

[contact.html](contact.html) 的門市選單是手寫的，增減門市時要一併修改。

### 最新消息

1. 在 [news/posts/](news/posts/) 新增 Markdown 檔，檔名格式為 `YYYY-MM-DD_主題.md`。
2. 在 [news/news.json](news/news.json) 加入一筆索引：

   | 欄位 | 說明 |
   | :--- | :--- |
   | `id` | 唯一識別碼，也用於公告連結 |
   | `title`、`excerpt`、`date` | 標題、摘要與日期（`YYYY-MM-DD`） |
   | `type` | `operation` 營運、`event` 活動、`system` 系統、`general` 一般 |
   | `pinned` | 設為 `true` 時置頂 |
   | `content` | 內文路徑，例如 `posts/2026-12-30_neihu-store-closure.md` |

3. 執行 `python scripts/build_seo.py`。

### 合作品牌

1. 將 Logo 放進 `assets/images/brand_logo/`，並在 [mapping/brand_logos.json](mapping/brand_logos.json) 新增品牌。沒有 Logo 的品牌會以名稱首字代替。
2. 將 JPG 或 PNG 轉為 WebP，再更新靜態內容：

   ```bash
   python scripts/convert_brand_logos_to_webp.py --dry-run
   python scripts/convert_brand_logos_to_webp.py
   python scripts/build_seo.py
   ```

轉檔成功後，腳本會更新 JSON 中的路徑並**刪除原始圖檔**，建議先用 `--dry-run` 預覽。

### 健康指引

健康資料可在 [docs/](docs/) 的 CSV 編輯，再同步回 JSON：

```bash
python scripts/update_health_json.py --docs-dir docs --json data/health-guidelines.json
python scripts/convert_health_data.py --out-dir docs
```

第一個指令更新主要資料 `data/health-guidelines.json`；第二個指令產生各物種的備援檔 `data/guidelines_*.json`，並重新匯出 CSV。過程中產生的 `data/temp_*.json` 是中繼檔，請勿提交。

### SEO 與社群分享圖

- **靜態內容**：`<!-- SEO:名稱:start -->` 與 `end` 之間的區塊及 `llms.txt` 由 `build_seo.py` 產生，請勿手動編輯。常見問題的文字也寫在這支腳本裡。
- **檢查**：`python scripts/build_seo.py --check` 會檢查內容是否過期，並找出頁面上與資料不符的門市數。
- **分享圖**：編輯 [og-image.svg](assets/images/og/og-image.svg) 後執行 `python scripts/build_og_image.py`，輸出 1200×630 的 JPG。需要 Chrome 或 Edge；電腦若沒有 Noto Serif TC，會改用其他字型。
- **Sitemap**：頁面內容有實質變動時，請手動更新 [sitemap.xml](sitemap.xml) 的 `lastmod`。

## 專案結構

```text
.
├── index.html、stores.html、news.html …   # 各頁面
├── assets/
│   ├── components/        # 共用頁首與頁尾
│   ├── css/               # 全站與門市頁樣式
│   ├── fonts/             # 台灣圖示字型、字碼對照表與授權說明
│   ├── images/            # Logo、品牌圖、公告圖與社群分享圖
│   └── js/
│       ├── load-header.js、load-footer.js   # 載入共用元件
│       ├── load-news.js                     # 公告列表
│       ├── store-locator.js                 # 門市定位、篩選與地圖
│       └── health-*.js                      # 健康小幫手：計算、介面、報告繪圖
├── data/                  # 健康指引 JSON
├── docs/                  # 健康資料 CSV 與開發文件
├── mapping/               # 門市與品牌資料、門市轉檔腳本
├── news/                  # 公告索引與 Markdown 內文
├── scripts/               # 靜態內容、圖片與健康資料的處理腳本
├── llms.txt               # 給 AI 讀取的網站摘要（自動產生）
├── robots.txt、sitemap.xml
└── requirements.txt       # Python 相依套件
```

## 開發文件

- [健康小幫手維護流程](docs/健康小幫手_維護流程.md)：CSV 欄位規範與資料同步步驟
- [健康小幫手開發指引](docs/開發指引文件.md)：計算邏輯與報告版面
- [台灣圖示字型對照表](assets/fonts/taiwan_icons_twicon.md)：字碼、名稱與網頁用法

## 問題回報與聯絡

本專案由宜加寵物生活館維護。

- **網站問題或建議**：[GitHub Issues](https://github.com/yichai-tw/yichai-tw.github.io/issues)
- **門市與商品諮詢**：[LINE 官方帳號](https://lin.ee/79ysbfnm)或 <yichai.service@gmail.com>

## 授權

Copyright © 1999–2026 宜加寵物生活館. All rights reserved.

台灣圖示字型另依其原始授權使用，詳見 [twicon_license.md](assets/fonts/twicon_license.md)。各品牌名稱與 Logo 的權利屬於原權利人。
