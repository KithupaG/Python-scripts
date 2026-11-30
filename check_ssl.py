import ssl
import socket
from datetime import datetime, timezone

def send_alert(domain: str, message: str):
    print(f"ALERT: {domain}: {message}")

DOMAINS = ["google.com", "github.com", "expired.badssl.com"]
WARNING_DAYS = 30
TIMEOUT = 5

def get_cert_expiry(hostname: str, port: int = 443) -> datetime:
    """Conncts to a host and return the SSL certificate's expiration date."""
    context = ssl.create_default_context()

    with socket.create_connection((hostname, port), timeout=TIMEOUT) as sock:
        with context.wrap_socket(sock, server_hostname=hostname) as ssock:
            cert = ssock.getpeercert()

    expiry_str = cert["notAfter"]
    expiry_date = datetime.strptime(expiry_str, "%b %d %H:%M:%S %Y %Z")
    return expiry_date.replace(tzinfo=timezone.utc)

def send_alert(domain: str, message: str):
    print(f"ALERT: {domain}: {message}")

def main():
    now = datetime.now(timezone.utc)

    for domain in DOMAINS:
        try:
            expiry_date = get_cert_expiry(domain)
            days_left = (expiry_date - now).days

            if days_left < 0:
                send_alert(domain, f"SSL certificate for {domain} has expired on {expiry_date}.")
            elif days_left < WARNING_DAYS:
                send_alert(domain, f"SSL certificate for {domain} will expire in {days_left} days on {expiry_date}.")
            else:
                print(f"SSL certificate for {domain} is valid and will expire in {days_left} days on {expiry_date}.")
        except Exception as e:
            send_alert(domain, f"Error checking SSL certificate: {e}")

if __name__ == "__main__":
    main()


# This program checks the SSL certificate expiration dates for a list of domains and sends alerts if they are expired or about to expire.