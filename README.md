<div align="center">

# Fitbit Analyzer

**Research tool for Fitbit data collection and analysis**

[English](#english) | [日本語](#日本語)

---

</div>

<a name="english"></a>
## English

### Setup

<details>
<summary>Installation Steps</summary>

#### 1. Install uv

**macOS / Linux:**
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**macOS (alternative via Homebrew):**
```bash
brew install uv
```

**Windows:**
```powershell
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

#### 2. Install dependencies
```bash
uv add python-dotenv fitbit matplotlib
```

#### 3. Create `.env` file
Create a `.env` file in the project root with your Fitbit API credentials:
```env
FITBIT_CLIENT_ID=your_client_id
FITBIT_CLIENT_SECRET=your_client_secret
```

#### 4. Place participant tokens
Store participant authentication tokens in the following structure:
```
config/tokens/participant_001.txt
config/tokens/participant_002.txt
```

</details>

### Usage

#### Retrieve heart rate data
```bash
# Get today's data
uv run src/get_heart_rate.py --participant 001

# Get data for a specific date
uv run src/get_heart_rate.py --participant 001 --date 2025-01-26
```

#### Visualization
```bash
# Visualize latest data
uv run src/visualize_heart_rate.py --participant 001

# Visualize data for a specific date
uv run src/visualize_heart_rate.py --participant 001 --date 20250126

# Save plot
uv run src/visualize_heart_rate.py --participant 001 --save
```

### Directory Structure
```
FitbitAnalyzer/
├── src/                     # Python source files
│   ├── get_heart_rate.py
│   └── visualize_heart_rate.py
├── config/
│   └── tokens/              # Participant tokens
│       ├── participant_001.txt
│       └── participant_002.txt
├── output/                  # Output data
│   └── participant_XXX/
│       ├── heart_rate_YYYYMMDD.json
│       └── heart_rate_YYYYMMDD.png
└── .env                     # API credentials
```

---

<a name="日本語"></a>
## 日本語

### セットアップ

<details>
<summary>インストール手順</summary>

#### 1. uvのインストール

**macOS / Linux:**
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**macOS（Homebrewでのインストールも可能）:**
```bash
brew install uv
```

**Windows:**
```powershell
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

#### 2. 依存関係のインストール
```bash
uv add python-dotenv fitbit matplotlib
```
- JupeterNotebokで行う場合
  ```bash
  uv add jupyter ipykernel matplotlib python-fitbit python-dotenv
  ```

#### 3. `.env` ファイルを作成
プロジェクトのルートディレクトリに`.env`ファイルを作成し、Fitbit APIの認証情報を設定します:
```env
FITBIT_CLIENT_ID=your_client_id
FITBIT_CLIENT_SECRET=your_client_secret
```

#### 4. 参加者のトークンを配置
以下の構造で参加者の認証トークンを保存します:
```
config/tokens/participant_001.txt
config/tokens/participant_002.txt
```

</details>

### 使い方

#### 心拍数データの取得
```bash
# 今日のデータを取得
uv run src/get_heart_rate.py --participant 001

# 特定の日のデータを取得
uv run src/get_heart_rate.py --participant 001 --date 2025-01-26
```

#### 可視化
```bash
# 最新のデータを可視化
uv run src/visualize_heart_rate.py --participant 001

# 特定の日のデータを可視化
uv run src/visualize_heart_rate.py --participant 001 --date 20250126

# プロットを保存
uv run src/visualize_heart_rate.py --participant 001 --save
```

### ディレクトリ構造
```
FitbitAnalyzer/
├── src/                     # Pythonソースファイル
│   ├── get_heart_rate.py
│   └── visualize_heart_rate.py
├── config/
│   └── tokens/              # 参加者のトークン
│       ├── participant_001.txt
│       └── participant_002.txt
├── output/                  # 出力データ
│   └── participant_XXX/
│       ├── heart_rate_YYYYMMDD.json
│       └── heart_rate_YYYYMMDD.png
└── .env                     # API認証情報
```

---

<div align="center">

**Developed with Claude (Anthropic AI Assistant)**

</div>