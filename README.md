
# fetch_narou_episodes

## 📗 概要

「小説家になろう」に掲載されている作品の各話を取得し、  
**各話ごとのテキストファイル（.txt）として保存する** Pythonツールです。

## 🪄 主な機能

- 指定した作品の**全話を一括取得**
- **各話ごとにテキストファイルとして保存**
- 話数付きファイル名で保存するため管理しやすい
- Pythonでシンプルに動作

## 🪄 使い方

### 1. 対象作品を指定する

`main.py` 内の設定値を編集し、取得したい作品のNコードを指定してください。

例:

```python
N_CODE = "n9736dt"
````

### 2. スクリプトを実行する

ターミナル（PowerShell など）で以下を実行します。

```powershell
python main.py
```

### 3. 出力結果を確認する

実行後、作品ごとの出力フォルダ内に、各話が `.txt` ファイルとして保存されます。

保存例:

```text
n9736dt/
 ├─ 001_第1話タイトル.txt
 ├─ 002_第2話タイトル.txt
 ├─ 003_第3話タイトル.txt
 ...
```

## 💻 開発環境

- Python（Python3）
- VSCode（Visual Studio Code）

## 🔨 開発環境構築

この手順は、**Windows環境で Python と VSCode が既にインストールされていること**を前提としています。

ターミナル（PowerShell）で、以下のコマンドを順に実行してください。

```powershell
# 実行ポリシーの一時的な変更
Set-ExecutionPolicy -ExecutionPolicy Bypass -Scope Process

# 仮想環境の作成
python -m venv venv

# 仮想環境の有効化
.\venv\Scripts\activate

# 依存関係のインストール
pip install -r requirements.txt
```

## ⚠️ 注意事項

- サイトへのアクセスは節度を守って行ってください。
- サイト構造の変更により、取得処理が動作しなくなる可能性があります。
- 取得したテキストの利用にあたっては、投稿サイトや作品の利用条件を確認してください。

## 🎫 ライセンス

- [MIT](LICENSE)  

## 👀 著者

- [Github](https://github.com/Rutile3)
- [X（旧Twitter）](https://x.com/Rutile_Sun)
- [Cosense（旧Scrapbox）](https://scrapbox.io/Rutile3-Tech/)  
