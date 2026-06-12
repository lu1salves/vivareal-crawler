import random
import time
from curl_cffi import requests as cffi_requests
from scrapy.http import HtmlResponse

BROWSER_POOL = [
    "chrome120",
    "chrome123",
    "chrome124",
    "chrome131",
    "chrome136",
    "chrome142",
    "chrome145",
    "chrome146",
    "firefox133",
    "firefox135",
    "firefox144",
    "firefox147",
    "edge99",
    "edge101",
    "safari180",
]

MAX_RETRIES = 5
RETRY_DELAY_403 = 2    # fixo — rotaciona IP/browser
RETRY_DELAY_429 = 10   # base — backoff exponencial


class CurlCffiDownloadMiddleware:

    @classmethod
    def from_crawler(cls, crawler):
        return cls()

    def process_request(self, request):
        headers = {
            k.decode(): v[0].decode()
            for k, v in request.headers.items()
        }

        proxy = request.meta.get("proxy")
        proxies = {"http": proxy, "https": proxy} if proxy else None

        response = None
        for attempt in range(MAX_RETRIES + 1):
            response = cffi_requests.request(
                method=request.method,
                url=request.url,
                headers=headers,
                data=request.body or None,
                impersonate=random.choice(BROWSER_POOL),
                proxies=proxies,
                allow_redirects=True,
            )

            if response.status_code not in (403, 429):
                break

            if attempt >= MAX_RETRIES:
                break

            if response.status_code == 429:
                retry_after = int(response.headers.get("Retry-After", 0))
                delay = retry_after if retry_after > 0 else RETRY_DELAY_429 * (2 ** attempt)
                time.sleep(delay)
            else:
                time.sleep(RETRY_DELAY_403)

        return HtmlResponse(
            url=response.url,
            status=response.status_code,
            headers=dict(response.headers),
            body=response.content,
            encoding=response.encoding or "utf-8",
            request=request,
        )
