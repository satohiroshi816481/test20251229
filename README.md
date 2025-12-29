# Python メール送信プログラム

Pythonでメールを送信するシンプルなプログラムです。

## 機能

- テキストメールの送信
- HTMLメールの送信
- 添付ファイル付きメールの送信
- 複数の受信者への送信

## 必要なもの

- Python 3.6以上
- SMTPサーバーへのアクセス（Gmail、Outlook等）

## 使い方

### 1. 設定ファイルの作成

`config.example.py`をコピーして`config.py`を作成し、実際の設定値を入力してください：

```bash
cp config.example.py config.py
```

### 2. プログラムの実行

```bash
python email_sender.py
```

または、Pythonスクリプトから直接使用：

```python
from email_sender import EmailSender

# メール送信オブジェクトの作成
sender = EmailSender(
    smtp_server='smtp.gmail.com',
    smtp_port=587,
    username='your_email@gmail.com',
    password='your_app_password'
)

# メール送信
sender.send_email(
    to_email='recipient@example.com',
    subject='こんにちは',
    body='これはテストメールです。'
)
```

## Gmail を使用する場合の注意

Gmailを使用する場合は、通常のパスワードではなく「アプリパスワード」を使用する必要があります：

1. Googleアカウントの2段階認証を有効にする
2. [アプリパスワード](https://myaccount.google.com/apppasswords)を生成
3. 生成されたパスワードを`config.py`に設定

## 設定例

### Gmail
- SMTP Server: `smtp.gmail.com`
- Port: `587`

### Outlook
- SMTP Server: `smtp-mail.outlook.com`
- Port: `587`

### Yahoo Mail
- SMTP Server: `smtp.mail.yahoo.com`
- Port: `587`

## ライセンス

MIT License
