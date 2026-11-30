
import os
import urllib.request
import urllib.parse

BARK_KEY = os.getenv("BARK_KEY")

if not BARK_KEY:
    raise SystemExit("ERROR: Chua cau hinh BARK_KEY trong GitHub Secrets")

title = "🚨 KIEM TRA BARK"
body = "Day la tin nhan thu nghiem.\nYeu cau reo lap trong 30 giay."

params = urllib.parse.urlencode({
    "call": "1",
    "sound": "alarm"
})

url = (
    f"https://api.day.app/{urllib.parse.quote(BARK_KEY, safe='')}/"
    f"{urllib.parse.quote(title, safe='')}/"
    f"{urllib.parse.quote(body, safe='')}?{params}"
)

try:
    request = urllib.request.Request(
        url,
        headers={"User-Agent": "GitHub-Actions-Bark-Test"}
    )

    with urllib.request.urlopen(request, timeout=20) as response:
        result = response.read().decode("utf-8")
        print("HTTP:", response.status)
        print("Bark response:", result)
        print("Da gui yeu cau Bark!")

except Exception as e:
    print("Bark ERROR:", str(e))
    raise
