# Email Client Application

Python email client using SMTP, IMAP, TCP notifications and Streamlit.

| File | Purpose |
| --- | --- |
| app.py | Streamlit email client |
| Notebooks/01_Setup.ipynb | TCP connectivity |
| Notebooks/02_SMTP_Send_Email.ipynb | Send email |
| Notebooks/03_IMAP_Receive_Email.ipynb | Receive email |
| Notebooks/04_TCP_Notification_Server.ipynb | Local notification server |
| Notebooks/05_Wireshark_Analysis.ipynb | Packet statistics |
| Notebooks/06_Performance_Measurements.ipynb | Latency and throughput |

SMTP: 465 (SSL) or 587 (STARTTLS). IMAP: 993 (SSL). Notification: 9999 (TCP).
Use test accounts. Keep passwords and sensitive captures private.
SMTP and IMAP captures are encrypted; the local notification payload is not.
