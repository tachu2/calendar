# calendar

Google Calendar から予定を取得し、ICS / CSV / Markdown 形式で出力するスクリプト。

## セットアップ

### 1. 依存ライブラリのインストール

```bash
make setup
```

### 2. Google Cloud Console の設定

1. [Google Cloud Console](https://console.cloud.google.com/) でプロジェクトを開く
2. **「APIとサービス」→「ライブラリ」** で **Google Calendar API** を有効化
3. **「APIとサービス」→「認証情報」** で OAuth 2.0 クライアント ID を作成し、`client_secret_*.json` をプロジェクトルートに配置
4. **「APIとサービス」→「OAuth 同意画面」→「テストユーザー」** に自分のアカウントを追加

### 3. 設定ファイルの作成

```bash
make config
```

`config.env` が生成されるので、内容を編集する。

```env
CALENDAR_NAME=マイカレンダー,別のカレンダー  # カンマ区切りで複数指定可
PERIOD_START=2026-05-01
PERIOD_END=2026-05-31
OUTPUT_FORMAT=ics,csv,list               # カンマ区切りで複数指定可
OUTPUT_DIR=./output
```

## 使い方

### 利用可能なカレンダーの一覧表示

```bash
make list-calendars
```

```
3 件のカレンダーが見つかりました:
  - SE
  - tachu.works@gmail.com
  - 日本の祝日
```

### 予定の取得・出力

```bash
make run
```

初回はブラウザが開いて Google 認証が求められる。認証後は `token.json` にキャッシュされ、2回目以降は自動でログインされる。

## 出力形式

| 形式 | ファイル | 用途 |
|------|----------|------|
| `ics` | `events_*.ics` | Google Calendar / Outlook / Apple Calendar にインポート |
| `csv` | `events_*.csv` | Google Calendar 公式 CSV 形式でインポート |
| `list` | `events_*.md` | Markdown 箇条書き (`開始–終了 タイトル`) |

出力ファイルは `OUTPUT_DIR`（デフォルト: `./output`）に保存される。

### list 形式のサンプル

```
- 2026-05-26 10:00–11:30 チームミーティング
- 2026-05-26 14:00–15:00 1on1
- 2026-05-27 終日イベント
```

## Makefile ターゲット

| コマンド | 内容 |
|----------|------|
| `make run` | 予定を取得して出力ファイルを生成 |
| `make list-calendars` | 利用可能なカレンダーの一覧を表示 |
| `make config` | `config.env` を初期作成 |
| `make setup` | 依存ライブラリをインストール |
