# Image Class Analyzer

外部APIで画像を分類し、その結果をデータベースに保存するフルスタックWebアプリケーションです。

## 技術スタック

- **バックエンド**: FastAPI (Python 3.13)
- **フロントエンド**: React.js
- **モックAPI**: FastAPI
- **データベース**: MySQL 8.0
- **インフラ**: Docker, Docker Compose

## セットアップ

### 必要なもの

- Docker
- Docker Compose

### インストール手順

1. リポジトリをクローンする

```bash
git clone 
cd image-class-analyzer
```

2. Docker Composeで起動する

```bash
docker-compose up
```

> 補足: 初回のビルドには数分かかることがあります。

### アクセス先

起動後、ブラウザで以下のURLを開いてください。

- フロントエンド: `http://localhost:3000`
- バックエンド: `http://localhost:8000`
- バックエンドのAPIドキュメント: `http://localhost:8000/docs`
- モックAPI: `http://localhost:8001`

## 使い方

1. ブラウザで `http://localhost:3000` を開く
2. 入力欄に画像のパスを入力する
3. 送信ボタンをクリックする
4. APIのレスポンスが画面に表示される

> 補足: 成功のレスポンスが返るのは
> `/image/d03f1d36ca69348c51aa/c413eac329e1c0d03/test.jpg` のみです。
> それ以外のパスはすべて失敗のレスポンスを返します。

レスポンスの例（成功時）:

```
Success: Yes
Message: success
Class: 3
Confidence: 0.8683
```

## データベース

MySQLは起動時に `init-db.sql` によって自動的に初期化されます。

**テーブル名**: `ai_analysis_log`

| カラム | 説明 |
|---|---|
| `id` | 主キー |
| `image_path` | 画像ファイルのパス |
| `success` | API呼び出しが成功したかどうか |
| `message` | レスポンスのメッセージ |
| `class` | 分類結果（成功時のみ） |
| `confidence` | 信頼度スコア（成功時のみ） |
| `request_timestamp` | リクエストを送信した時刻 |
| `response_timestamp` | レスポンスを受信した時刻 |

## トラブルシューティング

### ポートが競合する場合

3000番、8000番、8001番のいずれかのポートが既に使われている場合は、
`docker-compose.yml` のポート設定を変更してください。

### MySQLの接続エラーが出る場合

MySQLは起動が完了するまでに少し時間がかかることがあります。
以下のコマンドでログを確認してください。

```bash
docker-compose logs mysql
```

### ブラウザからアクセスできない場合

CORSの設定を確認してください。`backend/app/main.py` の `allow_origins` に
フロントエンドのURLが含まれている必要があります。

## ローカル開発

Docker Composeを使わずに実行する場合の手順です。

### バックエンド

```bash
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
ENVIRONMENT=development uvicorn app.main:app --reload
```

### フロントエンド

```bash
cd frontend
npm install
npm start
```

### モックAPI

```bash
cd mock-api
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app:app --host 0.0.0.0 --port 8001 --reload
```
