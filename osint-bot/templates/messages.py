"""
Message Templates — Centralized message strings.
"""

MAIN_MENU_TEXT = (
    "🕵️‍♂️ OSINT Investigation Bot\n\n"
    "Select a category to explore tools:"
)

HELP_TEXT = """🔍 OSINT Bot — Command Reference

🔎 OSINT Investigation
  /ip — IP geolocation & abuse check
  /domain — Domain analysis & DNS
  /user — Username search across platforms
  /malware — File hash scan (VirusTotal)
  /email — Email validation & breach check
  /phone — Phone number lookup
  /dork — Google dork generator
  /meta — EXIF metadata (send image)

🛡️ Advanced Security
  /vuln — CVE vulnerability scanner
  /darkweb — Breach monitor
  /news — Cybersecurity news feed
  /github — GitHub repo tracker

🛠️ CTF & Developer Tools
  /password — Secure password generator
  /run — Sandboxed code executor
  /encode — Hash & encoding tool

🌐 Network Reconnaissance
  /subdomain — Subdomain enumeration
  /dns — DNS record lookup
  /whois — WHOIS domain lookup
  /port — Port scanner

🔗 URL & QR Tools
  /urlscan — URL safety analyzer
  /qr — QR code generate/decode

📋 General
  /help — Show this message
  /stats — Your usage statistics
  /menu — Main menu"""
