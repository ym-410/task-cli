# task-cli
PostgreSQLとPythonを利用したCLI形式のタスク管理プログラム

## 機能
- タスク一覧の表示
- タスクの追加
- タスクを完了状態にする

## 使用技術
- Python
- PostgreSQL
- psycopg

## ディレクトリ構成
```text
task-cli/
├── main.py
├── db.py
├── schema.sql
└── README.md
```

## セットアップ
### 1. 仮想環境を作成
```bash
python3 -m venv .venv
sourve .venv/bin/activate
```
### 2. 必要なライブラリをインストール
```bash
pip install "psycopg[binary]"
```
### 3. PostgreSQLにデータベースを作成
```bash
createdb task_db
```
### 4. テーブルを作成
```bash
psql -d task_db -f schema.sql
```
## 使い方
### タスク一覧を表示
```bash
python3 main.py list
```
### タスクを追加
```bash
python3 main.py add "タスク名", "説明"
```
### タスクを完了にする
```bash
python3 main.py done 1
```
## データベース設計
### tasks
タスク本体を管理するテーブル

| カラム         | 説明                           |
| ----------- | ---------------------------- |
| id          | タスクID                        |
| title       | タスク名                         |
| description | タスクの説明                       |
| status      | todo / doing / done / wontdo |
| created_at  | 作成日時                         |

### task_steps
タスクに対して行った作業手順を管理するテーブル

| カラム        | 説明       |
| ---------- | -------- |
| id         | 手順ID     |
| task_id    | 紐づくタスクID |
| step_order | 手順番号     |
| action     | 行ったこと    |
| result     | 結果       |

### tags
タグを管理するテーブル

| カラム        | 説明       |
| ---------- | -------- |
| id         | 手順ID     |
| task_id    | 紐づくタスクID |
| step_order | 手順番号     |
| action     | 行ったこと    |
| result     | 結果       |

### task_tags
タスクとタグの対応関係を管理する中間テーブル

| カラム     | 説明    |
| ------- | ----- |
| task_id | タスクID |
| tag_id  | タグID  |



