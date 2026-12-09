"""
SSL Certificate Expiry Checker

This script connects to a specified domain over SSL/TLS, retrieves its 
SSL certificate, checks the expiration date, and calculates how many 
days are remaining before the certificate expires. 

It uses only Python's built-in standard library (ssl, socket, datetime).
"""

import ssl
import socket
from datetime import datetime

def check_ssl_expiry(hostname, port=443):
    """
    Connects to a hostname via SSL and returns the number of days until 
    the certificate expires, along with the expiration date string.
    """
    # Create a default SSL context for secure connection verification
    context = ssl.create_default_context()

    # Establish a socket connection and wrap it with SSL
    try:
        with socket.create_connection((hostname, port), timeout=5) as sock:
            with context.wrap_socket(sock, server_hostname=hostname) as ssock:
                # Retrieve the certificate in dictionary format
                cert = ssock.getpeercert()
    except Exception as e:
        return None, f"Failed to connect or retrieve certificate: {e}"

    # The 'notAfter' field contains the expiration date string
    # Example format: 'May 28 12:00:00 2025 GMT'
    expiry_str = cert.get('notAfter')
    
    if not expiry_str:
        return None, "Expiration date ('notAfter') not found in certificate."

    # Parse the date string into a datetime object
    # %b: Abbreviated month, %d: Day, %H:%M:%S: Time, %Y: Year, %Z: Timezone
    expiry_date = datetime.strptime(expiry_str, '%b %d %H:%M:%S %Y %Z')

    # Calculate remaining days
    current_date = datetime.utcnow()
    remaining_days = (expiry_date - current_date).days

    return remaining_days, expiry_date.strftime('%Y-%m-%d %H:%M:%S UTC')

if __name__ == "__main__":
    # Example domains to check
    domains_to_check = [
        "www.google.com",
        "github.com",
        "expired.badssl.com"  # Useful for testing invalid/expired certs
    ]

    print(f"{'Domain':<25} | {'Days Remaining':<15} | {'Expiration Date'}")
    print("-" * 65)

    for domain in domains_to_check:
        days, expiry_info = check_ssl_expiry(domain)
        
        if days is not None:
            status = f"{days} days"
            if days < 0:
                status = "EXPIRED!"
            elif days < 30:
                status = f"{days} days (WARNING)"
                
            print(f"{domain:<25} | {status:<15} | {expiry_info}")
        else:
            print(f"{domain:<25} | {'Error':<15} | {expiry_info}")
