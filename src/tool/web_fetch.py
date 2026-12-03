import urllib.request
from tool.tools import tool, _params


@tool(
    "web_fetch",
    "抓取一个网页或接口的文本内容。url 必须以 http 或 https 开头",
    _params(url="要访问的网页URL"),
)
def web_fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "my-agent"})
    with urllib.request.urlopen(req, timeout=10) as resp:
        return resp.read().decode("utf-8", errors="replace")
