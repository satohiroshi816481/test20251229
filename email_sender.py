#!/usr/bin/env python3
"""
メール送信プログラム
Pythonでメールを送信するシンプルなプログラムです
"""

import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
import os


class EmailSender:
    """メール送信クラス"""

    def __init__(self, smtp_server, smtp_port, username, password):
        """
        初期化

        Args:
            smtp_server: SMTPサーバーアドレス
            smtp_port: SMTPポート番号
            username: ログインユーザー名（メールアドレス）
            password: ログインパスワード
        """
        self.smtp_server = smtp_server
        self.smtp_port = smtp_port
        self.username = username
        self.password = password

    def send_email(self, to_email, subject, body, attachments=None, is_html=False):
        """
        メールを送信

        Args:
            to_email: 送信先メールアドレス（文字列またはリスト）
            subject: 件名
            body: 本文
            attachments: 添付ファイルのパスのリスト（オプション）
            is_html: HTMLメールとして送信する場合はTrue

        Returns:
            bool: 送信成功時True、失敗時False
        """
        try:
            # メッセージオブジェクトの作成
            msg = MIMEMultipart()
            msg['From'] = self.username
            msg['To'] = to_email if isinstance(to_email, str) else ', '.join(to_email)
            msg['Subject'] = subject

            # 本文の追加
            mime_type = 'html' if is_html else 'plain'
            msg.attach(MIMEText(body, mime_type, 'utf-8'))

            # 添付ファイルの追加
            if attachments:
                for file_path in attachments:
                    self._attach_file(msg, file_path)

            # SMTPサーバーに接続して送信
            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                server.starttls()  # TLS暗号化
                server.login(self.username, self.password)
                server.send_message(msg)

            print(f"✓ メールを送信しました: {to_email}")
            return True

        except Exception as e:
            print(f"✗ メール送信エラー: {str(e)}")
            return False

    def _attach_file(self, msg, file_path):
        """
        ファイルをメッセージに添付

        Args:
            msg: MIMEMultipartオブジェクト
            file_path: 添付するファイルのパス
        """
        if not os.path.exists(file_path):
            print(f"警告: ファイルが見つかりません: {file_path}")
            return

        with open(file_path, 'rb') as file:
            part = MIMEBase('application', 'octet-stream')
            part.set_payload(file.read())
            encoders.encode_base64(part)
            part.add_header(
                'Content-Disposition',
                f'attachment; filename= {os.path.basename(file_path)}'
            )
            msg.attach(part)


def main():
    """メイン関数（使用例）"""

    # 設定例（実際の値に置き換えてください）
    SMTP_SERVER = 'smtp.gmail.com'  # Gmailの場合
    SMTP_PORT = 587
    USERNAME = 'your_email@gmail.com'
    PASSWORD = 'your_app_password'  # アプリパスワードを使用してください

    # メール送信オブジェクトの作成
    sender = EmailSender(SMTP_SERVER, SMTP_PORT, USERNAME, PASSWORD)

    # テキストメールの送信
    sender.send_email(
        to_email='recipient@example.com',
        subject='テストメール',
        body='これはPythonから送信されたテストメールです。'
    )

    # HTMLメールの送信
    html_body = """
    <html>
        <body>
            <h1>HTMLメール</h1>
            <p>これは<strong>HTML形式</strong>のメールです。</p>
        </body>
    </html>
    """
    sender.send_email(
        to_email='recipient@example.com',
        subject='HTMLテストメール',
        body=html_body,
        is_html=True
    )

    # 添付ファイル付きメールの送信
    sender.send_email(
        to_email='recipient@example.com',
        subject='添付ファイル付きメール',
        body='添付ファイルを確認してください。',
        attachments=['document.pdf', 'image.jpg']
    )


if __name__ == '__main__':
    main()
