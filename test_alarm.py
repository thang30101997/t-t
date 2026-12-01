import os
import sys
import requests


def trigger_macrodroid_alarm() -> None:
    webhook_url = os.environ.get("MACRODROID_WEBHOOK_URL", "").strip()
    if not webhook_url:
        print(
            "Lỗi: Thiếu biến môi trường MACRODROID_WEBHOOK_URL. Hãy kiểm tra lại GitHub Secrets và file YAML.",
            file=sys.stderr,
        )
        sys.exit(1)

    payload = {
        "source": "github_actions",
        "event": "canhbao",
        "message": "Test rung bao thuc tu GitHub Actions",
    }

    try:
        response = requests.post(webhook_url, json=payload, timeout=15)
        if response.status_code in (404, 405):
            response = requests.get(webhook_url, timeout=15)

        response.raise_for_status()
        print(f"Đã gửi tín hiệu thành công! HTTP Status: {response.status_code}")
    except requests.RequestException as exc:
        print(f"Gửi webhook thất bại: {exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    trigger_macrodroid_alarm()
