import requests
import sys
import os

# Sadece yönetici paneli olabilecek yaygın yollar
ADMIN_PATHS = [
    "/admin", "/administrator", "/wp-admin", "/wp-login.php", "/admin.php",
    "/login", "/login.php", "/auth", "/auth.php", "/signin", "/signin.php",
    "/cp", "/cpanel", "/webmail", "/dashboard", "/control", "/panel",
    "/manager", "/moderator", "/staff", "/users", "/accounts", "/settings",
    "/config", "/setup", "/install", "/maintenance", "/backup", "/db",
    "/mysql", "/phpmyadmin", "/pma", "/myadmin", "/sql", "/console",
    "/shell", "/cmd", "/exec", "/run", "/api", "/rest", "/graphql",
    "/soap", "/xmlrpc", "/json", "/data", "/info", "/status", "/health",
    "/ping", "/test", "/demo", "/sample", "/example", "/guide", "/help",
    "/support", "/contact", "/about", "/team", "/careers", "/jobs",
    "/apply", "/resume", "/cv", "/portfolio", "/projects", "/cases",
    "/success", "/results", "/stats", "/analytics", "/reports", "/logs",
    "/audit", "/security", "/privacy", "/terms", "/policy", "/legal",
    "/compliance", "/gdpr", "/ccpa", "/hipaa", "/pci", "/iso", "/cert",
    "/ssl", "/certificate", "/backup", "/restore", "/database", "/server",
    "/hosting", "/dns", "/domain", "/domains", "/email", "/mail", "/inbox",
    "/messages", "/news", "/blog", "/articles", "/posts", "/pages",
    "/content", "/media", "/images", "/files", "/uploads", "/download",
    "/downloads", "/products", "/shop", "/store", "/cart", "/checkout",
    "/order", "/orders", "/invoice", "/invoices", "/payment", "/payments",
    "/transaction", "/transactions", "/refund", "/refunds", "/subscription",
    "/subscriptions", "/billing", "/billing_history", "/preferences",
    "/system", "/options", "/configuration"
]

def get_proxies():
    """proxies.txt dosyasından proxyleri okur."""
    proxies = []
    if os.path.exists('proxies.txt'):
        try:
            with open('proxies.txt', 'r') as f:
                for line in f:
                    line = line.strip()
                    if line:
                        proxies.append(line)
        except Exception as e:
            print(f"[!] Proxy dosyası okunamadı: {e}")
    return proxies

def check_admin(url):
    # URL sonu / ile bitmiyorsa ekle
    if not url.endswith('/'):
        url += '/'
    
    proxies = get_proxies()
    proxy_dict = None
    if proxies:
        # İlk proxy'yi kullan (veya sırayla deneyebilirsin, burada ilkini kullanıyoruz)
        # Eğer her path için farklı proxy denemek istersen, loop içinde proxy seçimi yapabilirsin.
        # Şimdilik ilk proxy'yi kullanalım.
        proxy_str = proxies[0]
        # Proxy formatı: http://ip:port veya socks5://ip:port
        if proxy_str.startswith('socks'):
            proxy_dict = {'http': proxy_str, 'https': proxy_str}
        else:
            proxy_dict = {'http': proxy_str, 'https': proxy_str}
    else:
        proxy_dict = None

    print(f"[+] Hedef: {url}")
    if proxy_dict:
        print("[+] Proxy Kullanılıyor:", list(proxy_dict.values())[0])
    else:
        print("[+] Direkt Bağlantı")

    found = False
    
    for path in ADMIN_PATHS:
        target_url = url + path.lstrip('/') # Başındaki slash'i temizle ve ekle
        
        try:
            response = requests.get(target_url, timeout=5, proxies=proxy_dict, verify=False)
            
            # 200 OK veya 301/302 (Yönlendirme) varsa admin paneli bulunmuş demektir.
            if response.status_code in [200, 301, 302]:
                print("\n========================================")
                print("BULUNDU! Yönetim Paneli Budur:")
                print(f"{target_url}")
                print("========================================\n")
                found = True
                break # Bulduktan sonra dur
                
        except requests.exceptions.RequestException as e:
            # Zaman aşımı veya bağlantı hatası olabilir, devam et
            continue

    if not found:
        print("\n[!] Hiçbir yönetici paneli bulunamadı.")

if __name__ == "__main__":
    print("--- Admin Paneli Bulucu ---")
    site_url = input("Site Bağlantısını ver (http veya https): ").strip()
    
    if not site_url:
        print("Lütfen bir URL girin.")
        sys.exit(1)
        
    check_admin(site_url)
