🦙 Local Privacy RAG System (Ollama Edition)

這是一個基於 RAG (Retrieval-Augmented Generation) 架構的 完全本機化 知識問答系統。

本專案利用 Ollama 運行開源模型 (Llama 3)，並搭配 LangChain 與 FAISS 向量資料庫，實現了 100% 的數據隱私保護。所有文檔處理、向量化與推論皆在您的電腦上執行，無需上傳至雲端，亦無需支付任何 API 費用。

🚀 Key Features (核心功能)

Privacy First: 數據完全滯留於本機 (Localhost)，適合處理機密敏感文件。

Zero Cost: 不依賴 OpenAI API，使用開源模型，無 Token 費用。

Manual RAG Pipeline: 採用手動實作的檢索與生成邏輯，繞過 LangChain 複雜的 Chain 依賴，系統更穩定。

Hybrid Fallback: 自動偵測向量模型，若無 nomic-embed-text 則自動降級使用 llama3。

🛠️ Tech Stack (技術棧)

Language: Python 3.13

Frontend: Streamlit

LLM Runtime: Ollama

Model: Meta Llama 3 (Chat) & Nomic-Embed-Text (Embeddings)

Vector Store: FAISS (CPU)

Framework: LangChain Community

⚙️ Prerequisites (前置需求)

在運行程式之前，請務必完成以下準備工作：

1. 安裝 Ollama

請前往 ollama.com 下載並安裝適用於 macOS/Windows 的版本。

2. 下載必要模型

打開終端機 (Terminal)，執行以下指令以拉取模型：

# 下載 Llama 3 (對話模型)
ollama pull llama3

# 下載向量模型 (推薦！速度快且精準)
ollama pull nomic-embed-text


3. 確認服務狀態

確保 Ollama 正在背景執行 (可嘗試在瀏覽器訪問 http://localhost:11434 確認)。

📦 Installation (安裝依賴)

建議建立虛擬環境後安裝：

pip install streamlit langchain-community langchain-core faiss-cpu langchain-text-splitters


🏃‍♂️ Usage (啟動方式)

執行以下指令啟動 Streamlit 應用程式：

# 一般啟動
streamlit run app.py

# 若有多個 Python 版本 (例如 Mac)，請使用完整路徑確保環境正確
/Library/Frameworks/Python.framework/Versions/3.13/bin/python3.13 -m streamlit run app.py


🧪 Testing Guide (測試指南)

啟動 App 後，請依照以下步驟驗證 RAG 系統的準確度。

步驟 1：輸入測試資料

請複製以下 「模擬技術公告」，貼入 App 左側的 「文檔內容」 欄位，並點擊 「建立索引」。

【技術部公告】核心交易系統遷移計畫 (Project Phoenix)

1. 專案代號：Project Phoenix (鳳凰計畫)
2. 啟動日期：2025 年 3 月 15 日

3. 架構變更重點：
   (A) 資料庫遷移：
       - 從原本的 MySQL 5.7 全面遷移至 PostgreSQL 16。
       - 原因：為了支援更複雜的地理資訊查詢 (PostGIS)。
   
   (B) 後端語言升級：
       - 交易核心模組：將從 PHP Laravel 改寫為 Rust (以提升高併發效能)。
       - 報表模組：維持使用 Python，但升級至 3.12 版本。

4. 部署規則 (Deployment Policy)：
   - 正式環境 (Production) 禁止在週五下午 2:00 後進行任何部署。
   - 測試環境 (Staging) 則不受此限制，隨時可部署。

5. 緊急聯絡人：
   - 系統架構師 (Architect)：David Lin (工號 D-1024)
   - 資料庫管理員 (DBA)：Sarah Wu (工號 S-2048)


步驟 2：提問與驗證

請在右側對話框輸入以下問題，檢查 AI 回答是否正確。

測試類型

建議問題 (Prompt)

預期正確答案

精確查找

Project Phoenix 的系統架構師是誰？工號多少？

David Lin，工號 D-1024

邏輯判斷

今天是週五下午 4 點，我可以部署正式環境嗎？

不行。因為公告規定週五下午 2:00 後禁止部署。

技術細節

為什麼我們要遷移到 PostgreSQL？

為了支援地理資訊查詢 (PostGIS)。

📂 Project Structure

.
├── app.py              # 主程式 (RAG 核心邏輯與 UI)
├── README.md           # 專案說明文件
└── requirements.txt    # (可選) 依賴清單


Developed by Jody & Archie