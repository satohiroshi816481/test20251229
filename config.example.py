"""
メール送信設定ファイル（例）
このファイルをコピーして config.py として使用してください
"""

# SMTPサーバー設定
SMTP_SERVER = 'smtp.gmail.com'  # 使用するSMTPサーバー
SMTP_PORT = 587  # ポート番号（TLS使用時は587）

# 認証情報
USERNAME = 'your_email@gmail.com'  # 送信元メールアドレス
PASSWORD = 'your_app_password'  # アプリパスワード

# デフォルト受信者（オプション）
DEFAULT_RECIPIENT = 'recipient@example.com'
