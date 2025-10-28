
import pandas as pd

# Sample URLs (5 safe, 5 phishing-like)
urls = [
    "https://www.google.com",
    "https://www.amazon.in",
    "https://www.wikipedia.org",
    "https://www.microsoft.com",
    "https://www.github.com",
    "http://secure-login-go0gle.com",
    "http://update-facebook.xyz",
    "https://bankofamerica-login.net",
    "http://paypal-account-verify.ru",
    "https://secure-login123.com"
]

def analyze_url(url):
    result = {
        "URL": url,
        "Length": len(url),
        "Contains_@": "@" in url,
        "Dots": url.count('.'),
        "Uses_HTTPS": url.startswith("https"),
        "Result": "Safe"
    }

    if result["Length"] > 75 or result["Contains_@"] or result["Dots"] > 3 or not result["Uses_HTTPS"]:
        result["Result"] = "Suspicious"
    return result

# Analyze URLs
results = [analyze_url(u) for u in urls]
df = pd.DataFrame(results)

# Save results
df.to_csv("phishing_detection_results.csv", index=False)
print(df)
print("\nAnalysis complete! Results saved to phishing_detection_results.csv")
