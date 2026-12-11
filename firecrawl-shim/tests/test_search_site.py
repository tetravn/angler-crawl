"""#38: toán tử site: phải được tôn trọng kể cả khi engine bỏ qua nó."""
from app.search import site_filter

RAW = [{"url": "https://silknet.com/en/terms"},
       {"url": "https://www.silknet.com/static/x.pdf"},
       {"url": "https://business.silknet.com/auth"},
       {"url": "https://dictionary.cambridge.org/vi/dictionary/english/terms"},
       {"url": "https://notsilknet.com/terms"}]


def test_loc_theo_site():
    urls = [r["url"] for r in site_filter(RAW, "site:silknet.com terms")]
    assert urls == [RAW[0]["url"], RAW[1]["url"], RAW[2]["url"]]


def test_nhieu_site_la_hoac():
    urls = [r["url"] for r in site_filter(RAW, "terms site:cambridge.org SITE:notsilknet.com")]
    assert urls == [RAW[3]["url"], RAW[4]["url"]]


def test_khong_co_site_giu_nguyen():
    assert site_filter(RAW, "silknet terms") == RAW
