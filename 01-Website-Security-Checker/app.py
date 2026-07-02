print("🔍WEBSITE URL SECURITY CHECKER🔍")
url = input("\nEnter a website URL: ")

if url.startswith("https://"):
    print("🔒 This website uses HTTPS (secure)")
elif url    .startswith("http://"):
    print("🔓 This websites uses HTTP (not secure)")
else:
    print("⚠️ This does not look like a complete URL" )