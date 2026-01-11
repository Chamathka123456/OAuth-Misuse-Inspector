import requests

def check_oauth(url):
    print(f"[+] Inspecting OAuth endpoint: {url}")
    if "state=" not in url:
        print("[!] Warning: Missing OAuth state parameter (CSRF risk)")
    else:
        print("[✓] State parameter detected")

    if "redirect_uri=http://" in url:
        print("[!] Insecure redirect URI detected")
    else:
        print("[✓] Redirect URI looks secure")

if __name__ == "__main__":
    target = input("Enter OAuth authorization URL: ")
    check_oauth(target)
