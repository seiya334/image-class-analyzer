# Image Class Analyzer

外部APIをコールして画像を分類し、結果をデータベースに記録するシステム。※審査課題です。

## 技術スタック

- **バックエンド**: FastAPI (Python 3.13)
- **フロントエンド**: React.js
- **テスト用API**: FastAPI
- **データベース**: MySQL 8.0
- **コンテナ化**: Docker, Docker Compose

## セットアップ

### 必要環境

- Docker
- Docker Compose

### インストール手順

1. リポジトリをクローン
```bash
git clone 
cd image-class-analyzer
```

2. Docker Composeで起動
```bash
docker-compose up
```

初回起動時はイメージのビルドに数分かかります。

### アクセス方法

起動完了後、以下にアクセスしてください：

- フロントエンド: `http://localhost:3000`
- バックエンド: `http://localhost:8000`
- バックエンド API ドキュメント: `http://localhost:8000/docs`
- テスト用API: `http://localhost:8001`

## 使用方法

1. ブラウザで`http://localhost:3000`を開く
2. 画像パスを入力欄に入力（`/image/d03f1d36ca69348c51aa/c413eac329e1c0d03/test.jpg`以外は失敗の結果を返すようにしています。）
3. 送信ボタンをクリック
4. APIからのレスポンスが画面に表示されます

レスポンス例（成功）：
```
Success: Yes
Message: success
Class: 3
Confidence: 0.8683
```

## データベース

MySQLは起動時に`init-db.sql`で自動初期化されます。

テーブル：`ai_analysis_log`

カラム：
- `id`: 主キー
- `image_path`: 画像ファイルパス
- `success`: API呼び出しの成否
- `message`: レスポンスメッセージ
- `class`: 分類結果（成功時のみ）
- `confidence`: 信頼度（成功時のみ）
- `request_timestamp`: リクエスト送信時刻
- `response_timestamp`: レスポンス受信時刻

## トラブルシューティング

### ポート競合エラー

ポート3000、8000、8001が使用中の場合、`docker-compose.yml`のポート設定を変更してください。

### MySQLコネクションエラー

MySQLが起動完了までに時間がかかる場合があります。ログで確認：
```bash
docker-compose logs mysql
```

### ブラウザからアクセスできない

CORS設定を確認してください。`backend/app/main.py`の`allow_origins`でフロントエンドのURLが許可されていることを確認してください。

## ローカル開発

Docker Composeではなく、ホストマシンで直接実行する場合：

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

### テスト用API
```bash
cd mock-api
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app:app --host 0.0.0.0 --port 8001 --reload
```
