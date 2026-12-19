import streamlit as st
import smtplib
import imaplib
import email
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.header import decode_header
import socket
import time

st.set_page_config(page_title="Email Client", page_icon="✉️", layout="wide")

SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 465
IMAP_SERVER = "imap.gmail.com"
IMAP_PORT = 993
NOTIFICATION_HOST = "127.0.0.1"
NOTIFICATION_PORT = 9999

def send_notification(message):
    try:
        with socket.create_connection((NOTIFICATION_HOST, NOTIFICATION_PORT), timeout=3) as client:
            client.sendall(message.encode("utf-8"))
        return True
    except Exception as error:
        print("Notification not sent:", error)
        return False

def send_email(sender, password, recipient, subject, body):
    try:
        message = MIMEMultipart()
        message["From"] = sender
        message["To"] = recipient
        message["Subject"] = subject
        message.attach(MIMEText(body, "plain"))

        with smtplib.SMTP_SSL(SMTP_SERVER, SMTP_PORT, timeout=20) as server:
            server.login(sender, password)
            server.send_message(message)

        send_notification("Email Sent Successfully")
        return True, "Email sent successfully."
    except Exception as error:
        send_notification("Email Sending Failed")
        return False, str(error)

def decode_email_subject(subject):
    if not subject:
        return "(No subject)"
    result = ""
    for part, encoding in decode_header(subject):
        if isinstance(part, bytes):
            result += part.decode(encoding or "utf-8", errors="replace")
        else:
            result += part
    return result

def get_latest_email(username, password):
    mail = None
    try:
        mail = imaplib.IMAP4_SSL(IMAP_SERVER, IMAP_PORT, timeout=20)
        mail.login(username, password)

        status, _ = mail.select("INBOX")
        if status != "OK":
            raise Exception("Could not open Inbox.")

        status, data = mail.search(None, "ALL")
        if status != "OK":
            raise Exception("Could not search Inbox.")

        ids = data[0].split()
        if not ids:
            return None, "Inbox is empty.", None

        latest_id = ids[-1].decode()
        status, message_data = mail.fetch(ids[-1], "(RFC822)")
        if status != "OK":
            raise Exception("Could not fetch the latest email.")

        raw_email = None
        for item in message_data:
            if isinstance(item, tuple):
                raw_email = item[1]
                break
        if raw_email is None:
            raise Exception("Email content was not returned.")

        msg = email.message_from_bytes(raw_email)
        subject = decode_email_subject(msg.get("Subject"))
        body = ""

        if msg.is_multipart():
            for part in msg.walk():
                if part.get_content_type() == "text/plain" and "attachment" not in str(part.get("Content-Disposition", "")):
                    payload = part.get_payload(decode=True)
                    if payload:
                        body = payload.decode(part.get_content_charset() or "utf-8", errors="replace")
                        break
        else:
            payload = msg.get_payload(decode=True)
            if payload:
                body = payload.decode(msg.get_content_charset() or "utf-8", errors="replace")

        send_notification("Email Received Successfully")
        return {"id": latest_id, "subject": subject, "body": body}, "Latest email received.", None

    except Exception as error:
        send_notification("Email Receiving Failed")
        return None, "Email receiving failed.", str(error)
    finally:
        if mail is not None:
            try:
                mail.logout()
            except Exception:
                pass

def desktop_notification(title, message):
    try:
        from plyer import notification
        notification.notify(title=title, message=message[:180], timeout=5)
        return True
    except Exception:
        return False

st.title("✉️ Email Client Application")
st.caption("A simple SMTP and IMAP email client for the Computer Networks project.")

with st.sidebar:
    st.header("Email account")
    sender = st.text_input("Gmail address")
    password = st.text_input("Gmail App Password", type="password")
    st.caption("Use a separate test account and a Google App Password. Never share your password.")

tab_send, tab_receive, tab_help = st.tabs(["Send Email", "Receive Email", "How to use"])

with tab_send:
    st.subheader("Compose a message")
    recipient = st.text_input("Recipient email")
    subject = st.text_input("Subject")
    body = st.text_area("Message", height=180, placeholder="Write your message here...")
    if st.button("Send Email", type="primary"):
        if not all([sender, password, recipient, subject, body]):
            st.warning("Please fill in all fields.")
        else:
            with st.spinner("Sending email..."):
                start = time.perf_counter()
                success, result = send_email(sender, password, recipient, subject, body)
                elapsed = time.perf_counter() - start
            if success:
                st.success(result)
            else:
                st.error(result)
            st.info(f"Operation time: {elapsed:.3f} seconds")

with tab_receive:
    st.subheader("Latest Inbox message")
    if st.button("Check Inbox", type="primary"):
        if not sender or not password:
            st.warning("Enter your Gmail address and App Password in the sidebar.")
        else:
            with st.spinner("Connecting to Inbox..."):
                start = time.perf_counter()
                message, status, error = get_latest_email(sender, password)
                elapsed = time.perf_counter() - start
            if message:
                st.success(status)
                st.markdown(f"**Subject:** {message['subject']}")
                st.text_area("Email body", message["body"], height=220, disabled=True)
                if st.session_state.get("last_message_id") != message["id"]:
                    if st.session_state.get("last_message_id") is not None:
                        notified = desktop_notification("New email received", message["subject"])
                        if notified:
                            st.caption("Desktop notification displayed.")
                    st.session_state["last_message_id"] = message["id"]
            elif error:
                st.error(f"{status} {error}")
            else:
                st.info(status)
            st.caption(f"Operation time: {elapsed:.3f} seconds")

with tab_help:
    st.subheader("Connection settings")
    st.markdown("""
    - SMTP server: `smtp.gmail.com`
    - SMTP port: `465` (SSL)
    - IMAP server: `imap.gmail.com`
    - IMAP port: `993` (SSL)
    - Local notification server: `127.0.0.1:9999`

    **Before using the app:**
    1. Use a separate Gmail test account.
    2. Enable 2-Step Verification and create an App Password.
    3. Enable IMAP in Gmail settings if required.
    4. Start the TCP notification server from Notebook 04 if you want to see local server messages.

    The app's desktop notification is shown when a different latest message is detected after clicking Check Inbox. It is not a continuously running background watcher.
    """)
