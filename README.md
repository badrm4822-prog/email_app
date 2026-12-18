# Email Client Application

A simple Python Computer Networks project using SMTP, IMAP, TCP sockets, Wireshark, and Streamlit.

## Project structure

- `Notebooks/01_Setup.ipynb` – environment setup and connection tests
- `Notebooks/02_SMTP_Send_Email.ipynb` – send email using SMTP
- `Notebooks/03_IMAP_Receive_Email.ipynb` – receive the latest email using IMAP
- `Notebooks/04_TCP_Notification_Server.ipynb` – local TCP notification server
- `Notebooks/05_Wireshark_Analysis.ipynb` – packet capture guide and CSV analysis
- `Notebooks/06_Performance_Measurements.ipynb` – latency, packet count, bytes, throughput
- `Notebooks/07_Streamlit_GUI_and_Push.ipynb` – GUI launch and push-notification guide
- `app.py` – Streamlit application launcher
- `requirements.txt` – Python packages
- `report/` – report template location
- `screenshots/` – save your own Wireshark screenshots here

## Requirements

- Anaconda or Python 3
- Internet connection
- Wireshark
- A separate Gmail test account
- Gmail App Password

## Gmail preparation

1. Use a separate Gmail account for testing.
2. Enable 2-Step Verification.
3. Create a Google App Password.
4. Enable IMAP in Gmail settings if it is not already enabled.
5. Use the App Password in the notebook or Streamlit sidebar, not your normal Gmail password.

Google instructions: https://support.google.com/accounts/answer/185833

## Run with Anaconda

Open Anaconda Prompt, navigate to this folder, then run:

```bash
pip install -r requirements.txt
jupyter notebook
```

Open the notebooks in order, from `01_Setup.ipynb` to `07_Streamlit_GUI_and_Push.ipynb`.

## Run the Streamlit GUI

In Anaconda Prompt, from this folder:

```bash
streamlit run app.py
```

The app opens in your browser. Keep the terminal running while using it.

## Wireshark filters

- SMTP: `tcp.port == 465 || tcp.port == 587`
- IMAP: `tcp.port == 993`
- Notification: `tcp.port == 9999`

SMTP and IMAP are encrypted with TLS. In a normal packet capture, application commands and email content are not readable. Capture the TCP handshake, TLS handshake, encrypted traffic, packet sizes, and timing. The local notification connection on port 9999 is not encrypted and its short text payload can be visible.

## Important limitations

- Mail.tm provides a REST API for temporary email accounts; it does not provide the SMTP and IMAP access required for this assignment. This project uses Gmail's standard SMTP/IMAP endpoints for testing.
- The Plyer notification is triggered when the app detects a different latest message after the user clicks **Check Inbox**. It is not a background watcher while the app is closed.
- Wireshark screenshots and performance values must come from your own runs. Do not use invented results.
- Never upload passwords, App Passwords, private emails, or sensitive packet captures to GitHub.
