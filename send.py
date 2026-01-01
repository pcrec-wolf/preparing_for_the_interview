import email
import smtplib
import imaplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

GMAIL_SMTP = "smtp.gmail.com"
GMAIL_IMAP = "imap.gmail.com"

# Лучше использовать переменные окружения или конфиг-файлы
login = 'login@gmail.com'
password = 'qwerty'  # В реальном приложении получать из безопасного источника
subject = 'Subject'
recipients = ['vasya@email.com', 'petya@email.com']
message = 'Message'
header = None


def send_email():
    try:
        # Создание сообщения
        msg = MIMEMultipart()
        msg['From'] = login
        msg['To'] = ', '.join(recipients)
        msg['Subject'] = subject
        msg.attach(MIMEText(message))

        # Отправка
        with smtplib.SMTP(GMAIL_SMTP, 587) as server:
            server.ehlo()
            server.starttls()
            server.ehlo()
            server.login(login, password)
            server.sendmail(login, recipients, msg.as_string())

        print("Email sent successfully")

    except Exception as e:
        print(f"Failed to send email: {e}")


def receive_email():
    try:
        # Получение письма
        mail = imaplib.IMAP4_SSL(GMAIL_IMAP)
        mail.login(login, password)
        mail.select("inbox")

        # Безопасное формирование критерия
        if header:
            criterion = f'(HEADER Subject "{header}")'
        else:
            criterion = 'ALL'

        result, data = mail.uid('search', None, criterion)

        if not data[0]:
            print('There are no letters with current header')
            mail.logout()
            return

        latest_email_uid = data[0].split()[-1]
        result, data = mail.uid('fetch', latest_email_uid, '(RFC822)')

        if data[0] is None:
            print("No data received")
            mail.logout()
            return

        raw_email = data[0][1]

        # Обработка в зависимости от типа
        if isinstance(raw_email, bytes):
            email_message = email.message_from_bytes(raw_email)
        else:
            email_message = email.message_from_string(str(raw_email))

        print("Email received successfully")
        mail.logout()

    except Exception as e:
        print(f"Failed to receive email: {e}")


if __name__ == "__main__":
    send_email()
    receive_email()