#!/usr/bin/env python3
"""Sinh 6 trang SEO tĩnh cho tikila.vn vào thư mục website/ của repo."""
import json, os, sys, html

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
SITE = "https://tikila.vn"
TODAY = __import__("datetime").date.today().isoformat()

NAV = [
    ("/thiet-bi-thanh-toan-may-giat/", "Sản phẩm"),
    ("/bang-gia/", "Bảng giá"),
    ("/giai-phap-nha-tro/", "Giải pháp"),
    ("/huong-dan-lap-dat/", "Lắp đặt"),
    ("/hoi-dap/", "Hỏi đáp"),
    ("/lien-he/", "Liên hệ"),
]

CTA = """
<section class="cta band"><div class="wrap">
  <h2>Muốn biết khu trọ của bạn lắp hết bao nhiêu?</h2>
  <p>Để lại số điện thoại hoặc nhắn Zalo, kỹ thuật TIKILA tư vấn miễn phí theo số máy và loại máy bạn đang có.</p>
  <div class="ctas">
    <a class="btn o" href="https://zalo.me/0776221555" rel="nofollow">Zalo miền Bắc 0776 221 555</a>
    <a class="btn o" href="https://zalo.me/0383838887" rel="nofollow">Zalo miền Nam 0383 838 887</a>
    <a class="btn g" href="/#lien-he">Để lại số điện thoại</a>
  </div>
</div></section>"""


def page(slug, title, desc, h1, lead, body, crumb, extra_ld=None, cta=True):
    url = f"{SITE}{slug}"
    cur = ' aria-current="page"'
    nav = "".join(
        f'<a href="{h}"{cur if h == slug else ""}>{t}</a>' for h, t in NAV
    )
    ld = [{
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Trang chủ", "item": f"{SITE}/"},
            {"@type": "ListItem", "position": 2, "name": crumb, "item": url},
        ],
    }, {
        "@type": "WebPage", "@id": url, "url": url, "name": title,
        "description": desc, "inLanguage": "vi",
        "isPartOf": {"@type": "WebSite", "url": f"{SITE}/", "name": "TIKILA Smart Pay"},
        "publisher": {"@id": f"{SITE}/#org"},
    }]
    if extra_ld:
        ld += extra_ld
    ldjson = json.dumps({"@context": "https://schema.org", "@graph": ld}, ensure_ascii=False, indent=1)
    e = html.escape
    return f"""<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index, follow">
<meta name="theme-color" content="#071d4a">
<meta property="og:type" content="website">
<meta property="og:locale" content="vi_VN">
<meta property="og:site_name" content="TIKILA Smart Pay">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/media/site/thuc-te-1.jpg">
<link rel="icon" href="/media/site/logo.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/trang.css">
<script type="application/ld+json">
{ldjson}
</script>
</head>
<body>
<header><div class="nav">
  <a class="logo" href="/"><img src="/media/site/logo.png" alt="TIKILA Smart Pay" width="34" height="34"><div><b>TIKILA</b><span>SMART PAY</span></div></a>
  <nav aria-label="Menu chính">{nav}</nav>
  <a class="btn o sm" href="/lien-he/">Tư vấn miễn phí</a>
</div></header>
<main>
<section class="hero band"><div class="wrap">
  <p class="crumb"><a href="/">Trang chủ</a> › {e(crumb)}</p>
  <h1>{h1}</h1>
  <p class="lead">{lead}</p>
</div></section>
<div class="band"><div class="wrap prose">
{body}
</div></div>
{CTA if cta else ""}
</main>
<footer class="band"><div class="wrap foot">
  <div><b>TIKILA Smart Pay</b><br>Máy giặt tự động thanh toán QR cho nhà trọ, ký túc xá, chung cư mini.</div>
  <div>Miền Bắc <a href="tel:0776221555">0776 221 555</a><br>Miền Nam <a href="tel:0383838887">0383 838 887</a><br><a href="https://www.facebook.com/profile.php?id=100076597380553" rel="noopener">Fanpage Máy giặt tự động</a></div>
  <div class="flinks">{nav}<a href="/chinh-sach-quyen-rieng-tu/">Chính sách quyền riêng tư</a></div>
</div></footer>
</body>
</html>
"""


def faq_ld(pairs):
    return {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q,
         "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in pairs]}


def faq_html(pairs):
    return "\n".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in pairs)


PAGES = {}

# ---------- 1. Sản phẩm ----------
PAGES["/thiet-bi-thanh-toan-may-giat/"] = page(
    "/thiet-bi-thanh-toan-may-giat/",
    "Thiết bị thanh toán máy giặt quét mã QR | TIKILA Smart Pay",
    "TIKILA Smart Pay: thiết bị thanh toán gắn vào máy giặt, máy sấy. Người thuê quét mã QR, máy tự chạy, tiền về thẳng tài khoản chủ trọ. Bảo hành 12 tháng.",
    "Thiết bị thanh toán máy giặt quét mã QR TIKILA Smart Pay",
    "Gắn TIKILA Smart Pay vào máy giặt đang có, người thuê quét mã QR là máy tự chạy, tiền về thẳng tài khoản của chủ trọ. Không còn đi thu tiền từng phòng.",
    """
<figure class="hero-img"><img src="/media/site/thuc-te-1.jpg" alt="Máy giặt nhà trọ đã lắp thiết bị thanh toán QR TIKILA Smart Pay" loading="eager"></figure>

<h2>TIKILA Smart Pay là gì?</h2>
<p><strong>TIKILA Smart Pay</strong> là thiết bị thanh toán nhỏ gắn lên bảng điều khiển của máy giặt hoặc máy sấy. Thiết bị biến máy giặt thường thành <strong>máy giặt tự động quét mã</strong>: người dùng quét mã QR bằng ví điện tử hoặc app ngân hàng, thanh toán xong máy tự khởi động. Chủ trọ không cần đứng thu tiền, không cần phát xu, không cần ghi sổ.</p>
<p>Đây là giải pháp dành cho <a href="/giai-phap-nha-tro/">nhà trọ, ký túc xá, chung cư mini</a> có máy giặt dùng chung, nơi việc thu tiền giặt từng phòng mất thời gian và dễ thất thoát.</p>

<h2>Máy giặt quét mã QR hoạt động thế nào?</h2>
<ol class="steps">
  <li><b>Chọn chương trình giặt.</b> Người dùng bỏ đồ vào máy, đóng cửa và chọn chương trình trên màn hình cảm ứng 2.8 inch.</li>
  <li><b>Quét mã QR thanh toán.</b> Màn hình hiện mã QR đúng số tiền. Quét bằng ví điện tử hoặc app ngân hàng bất kỳ.</li>
  <li><b>Máy tự chạy, tiền về tài khoản chủ trọ.</b> Khi thanh toán thành công, máy tự khởi động. Tiền vào thẳng tài khoản của bạn, TIKILA không giữ tiền.</li>
</ol>

<h2>Tính năng chính</h2>
<div class="grid">
  <div class="card"><h3>Tiền về thẳng tài khoản chủ trọ</h3><p>Thanh toán đi qua cổng thanh toán đối tác vào tài khoản ngân hàng của bạn, không qua trung gian giữ tiền.</p></div>
  <div class="card"><h3>Tự đặt giá mỗi lượt giặt</h3><p>Chủ trọ tự đặt và đổi giá bất cứ lúc nào, mỗi chương trình một giá.</p></div>
  <div class="card"><h3>Xem doanh thu trên điện thoại</h3><p>Theo dõi lượt giặt và doanh thu qua website. Có thể chia sẻ tài khoản xem cho người quản lý.</p></div>
  <div class="card"><h3>Khởi động máy từ xa</h3><p>Bật máy cho khách từ xa hoặc ngay trên màn hình cảm ứng khi cần.</p></div>
  <div class="card"><h3>Lắp cho cả máy sấy</h3><p>Dùng được cho hầu hết máy giặt phổ thông lồng đứng, lồng ngang và máy sấy.</p></div>
  <div class="card"><h3>Nhiều chương trình giặt</h3><p>Máy lồng ngang có 3 chương trình: giặt nhanh, giặt thường, giặt chuyên sâu. Một số model nâng lên 4 đến 5 chương trình.</p></div>
</div>

<h2>Thông số và yêu cầu</h2>
<table>
  <tr><th>Màn hình</th><td>Cảm ứng 2.8 inch, hiện mã QR và chương trình giặt</td></tr>
  <tr><th>Kết nối</th><td>Cần Wi-Fi tại khu giặt để hiện QR và xác nhận thanh toán</td></tr>
  <tr><th>Thanh toán</th><td>Ví điện tử và app ngân hàng (quét mã QR)</td></tr>
  <tr><th>Máy dùng được</th><td>Hầu hết máy giặt lồng đứng, lồng ngang phổ thông và máy sấy. Xem <a href="/huong-dan-lap-dat/">dòng máy tương thích</a></td></tr>
  <tr><th>Bảo hành</th><td>12 tháng, kỹ thuật phản hồi trong 48 giờ</td></tr>
  <tr><th>Lưu ý</th><td>Thiết bị không chống nước, nên đặt máy nơi có mái che</td></tr>
</table>

<h2>Vì sao chủ trọ chọn TIKILA?</h2>
<ul>
  <li><b>Tự động hoàn toàn.</b> Từ thanh toán đến khởi động máy đều tự động, không cần người trực.</li>
  <li><b>Kỹ thuật viên lắp tận nơi.</b> Việc lắp cần can thiệp mạch máy giặt nên luôn do kỹ thuật viên TIKILA làm, giá thiết bị đã gồm công lắp.</li>
  <li><b>Hỗ trợ cả miền Bắc và miền Nam.</b> Nhiều khu trọ ở Bắc Ninh, Bắc Giang, TP.HCM, Bình Dương đang dùng.</li>
  <li><b>Ổn định hơn loại "mua thời gian sử dụng".</b> TIKILA từng bán cả loại này nhưng thấy hay lỗi, nên khuyên chủ trọ dùng Smart Pay.</li>
</ul>
<p>Xem chi tiết chi phí ở trang <a href="/bang-gia/">bảng giá máy giặt quét mã QR</a>, hoặc đọc <a href="/hoi-dap/">câu hỏi thường gặp</a>.</p>
""",
    "Thiết bị thanh toán máy giặt",
    extra_ld=[{
        "@type": "Product",
        "name": "TIKILA Smart Pay - Thiết bị thanh toán QR cho máy giặt",
        "image": f"{SITE}/media/site/thuc-te-1.jpg",
        "description": "Thiết bị gắn vào máy giặt, máy sấy để người dùng quét mã QR thanh toán, máy tự chạy, tiền về thẳng tài khoản chủ trọ.",
        "brand": {"@type": "Brand", "name": "TIKILA"},
        "offers": {"@type": "AggregateOffer", "priceCurrency": "VND", "lowPrice": "2690000", "highPrice": "2990000",
                   "offerCount": "2", "availability": "https://schema.org/InStock", "url": f"{SITE}/bang-gia/"},
    }],
)

# ---------- 2. Bảng giá ----------
PAGES["/bang-gia/"] = page(
    "/bang-gia/",
    "Bảng giá máy giặt quét mã QR cho nhà trọ | TIKILA Smart Pay",
    "Giá thiết bị thanh toán máy giặt TIKILA: lồng đứng 2.690.000đ/máy, lồng ngang 2.990.000đ/máy, đã gồm lắp đặt. Phí dịch vụ 35.000đ/máy/tháng, gói 3, 6, 12 tháng.",
    "Bảng giá máy giặt quét mã QR TIKILA Smart Pay",
    "Giá tính theo từng máy, đã gồm công lắp đặt. Mua thiết bị một lần, sau đó chỉ đóng phí dịch vụ nhỏ hằng tháng để hệ thống chạy.",
    """
<h2>Giá thiết bị (trả một lần cho mỗi máy)</h2>
<div class="grid two">
  <div class="card price"><h3>Máy giặt lồng đứng</h3><p class="big">2.690.000đ</p><p>/ máy, đã gồm lắp đặt và chạy thử tại chỗ</p></div>
  <div class="card price"><h3>Máy giặt lồng ngang</h3><p class="big">2.990.000đ</p><p>/ máy, đã gồm lắp đặt và chạy thử tại chỗ</p></div>
</div>
<p>Máy sấy cũng lắp được, kỹ thuật sẽ báo giá theo loại máy khi tư vấn.</p>

<h2>Phí dịch vụ hằng tháng</h2>
<p>Phí dịch vụ chỉ <strong>35.000đ mỗi máy mỗi tháng</strong>, tương đương khoảng 1.200đ một ngày. Khoản này giữ cho hệ thống thanh toán, màn hình QR và trang xem doanh thu luôn hoạt động. Bạn đóng theo gói cho tiện:</p>
<table>
  <tr><th>Gói</th><th>Mỗi máy</th><th>Ghi chú</th></tr>
  <tr><td>3 tháng</td><td>105.000đ</td><td>Phù hợp để dùng thử</td></tr>
  <tr><td>6 tháng</td><td>210.000đ</td><td></td></tr>
  <tr><td>12 tháng</td><td><b>385.000đ</b></td><td>Trả 11 tháng, dùng 12 tháng</td></tr>
</table>
<p>Khi gần đến hạn, nhân viên TIKILA sẽ gọi báo trước. Nếu không gia hạn, hệ thống tạm ngừng cho đến khi đóng phí.</p>

<h2>Phí nhận tiền của cổng thanh toán</h2>
<p>Tiền giặt đi qua cổng thanh toán đối tác về tài khoản của bạn. Phí nhận tiền trực tiếp vào ngân hàng là <strong>1,5% mỗi giao dịch, do cổng thanh toán payOS thu</strong>, không phải TIKILA. Miễn phí <strong>600 giao dịch đầu tiên</strong> khi nhận tiền qua ACB, MB, BIDV, Kiên Long Bank, OCB và MSB (Hàng Hải). Riêng Kiên Long Bank, chủ trọ còn đăng ký thêm được từng gói 1.000 giao dịch miễn phí. Kỹ thuật sẽ hướng dẫn bạn chọn cách nhận tiền phù hợp khi lắp. Chuyển tiền qua VNPAY không chạy cuối tuần và ngày lễ.</p>

<h2>Giá đã gồm những gì?</h2>
<ul>
  <li>Thiết bị TIKILA Smart Pay và công lắp đặt tận nơi.</li>
  <li>Cài đặt giá, chương trình giặt và tài khoản xem doanh thu.</li>
  <li>Hợp đồng mua bán và hóa đơn đầy đủ.</li>
  <li><a href="/huong-dan-lap-dat/#bao-hanh">Bảo hành 12 tháng</a>, kỹ thuật phản hồi trong 48 giờ, thường nhanh hơn.</li>
</ul>
<p>TIKILA hiện không bán trả góp.</p>

<h2>Bao lâu thì hoàn vốn?</h2>
<p>Ví dụ một máy lồng đứng, mỗi lượt 20.000đ, khoảng 2 đến 3 lượt mỗi ngày: doanh thu một tháng đủ bù tiền thiết bị chỉ sau vài tháng, phần còn lại là tiền chủ trọ không còn phải đi thu tay. Bạn có thể tự nhập số phòng, số lượt giặt và giá của khu trọ mình vào <a href="/#hoan-von">công cụ tính hoàn vốn trên trang chủ</a>.</p>

<h2>Quy trình đặt lắp</h2>
<ol class="steps">
  <li><b>Tư vấn miễn phí</b> qua điện thoại hoặc Zalo, báo số máy và loại máy.</li>
  <li><b>Đặt cọc 50%</b> khi nhân viên gọi xác nhận.</li>
  <li><b>Lắp đặt ngày hôm sau</b>, trong vòng 48 giờ. Tỉnh xa sẽ hẹn lịch với kỹ thuật viên tại địa phương.</li>
</ol>
<p>Còn băn khoăn? Xem <a href="/hoi-dap/">hỏi đáp về giá và bảo hành</a>.</p>
""",
    "Bảng giá",
    extra_ld=[{
        "@type": "Product",
        "name": "TIKILA Smart Pay - Thiết bị thanh toán QR cho máy giặt",
        "brand": {"@type": "Brand", "name": "TIKILA"},
        "image": f"{SITE}/media/site/thuc-te-1.jpg",
        "description": "Thiết bị thanh toán QR cho máy giặt nhà trọ, giá theo từng máy, đã gồm lắp đặt.",
        "offers": [
            {"@type": "Offer", "name": "Thiết bị cho máy giặt lồng đứng", "price": "2690000", "priceCurrency": "VND",
             "availability": "https://schema.org/InStock", "url": f"{SITE}/bang-gia/", "seller": {"@id": f"{SITE}/#org"}},
            {"@type": "Offer", "name": "Thiết bị cho máy giặt lồng ngang", "price": "2990000", "priceCurrency": "VND",
             "availability": "https://schema.org/InStock", "url": f"{SITE}/bang-gia/", "seller": {"@id": f"{SITE}/#org"}},
        ],
    }],
)

# ---------- 3. Giải pháp ----------
PAGES["/giai-phap-nha-tro/"] = page(
    "/giai-phap-nha-tro/",
    "Máy giặt thu tiền tự động cho nhà trọ, ký túc xá | TIKILA",
    "Giải pháp máy giặt thu tiền tự động cho nhà trọ, ký túc xá, chung cư mini: khách thuê quét QR tự giặt, chủ trọ không phải thu tiền, xem doanh thu trên điện thoại.",
    "Máy giặt thu tiền tự động cho nhà trọ, ký túc xá, chung cư mini",
    "Máy giặt chung là tiện ích khách thuê cần, nhưng thu tiền giặt từng phòng lại là việc mệt nhất. TIKILA Smart Pay để máy tự thu tiền, chủ trọ chỉ cần xem doanh thu.",
    """
<h2>Những rắc rối quen thuộc của chủ trọ</h2>
<ul>
  <li>Phải ghi sổ, nhắc từng phòng trả tiền giặt, cuối tháng cộng lại vẫn hụt.</li>
  <li>Khách giặt lúc nửa đêm, không ai trực để thu tiền.</li>
  <li>Dùng máy bỏ xu hay thẻ thì phải đi đổi xu, nạp thẻ, đếm tiền lẻ.</li>
  <li>Khách tự ý bật máy, giặt quá nhiều, máy nhanh hỏng mà không ai chịu.</li>
</ul>
<p>Với <a href="/thiet-bi-thanh-toan-may-giat/">thiết bị thanh toán máy giặt TIKILA Smart Pay</a>, máy chỉ chạy khi đã thanh toán. Không cần người trực, không có tiền mặt, mọi lượt giặt đều được ghi lại.</p>

<h2>Giải pháp cho từng mô hình</h2>
<div class="grid">
  <div class="card"><h3>Nhà trọ, dãy trọ công nhân</h3><p>Một vài máy giặt dùng chung cho cả dãy phòng. Khách thuê tự quét QR, chủ trọ không còn đi thu tiền. Rất phổ biến ở các khu trọ gần khu công nghiệp Bắc Ninh, Bắc Giang, Bình Dương, Đồng Nai.</p></div>
  <div class="card"><h3>Ký túc xá</h3><p>Phòng giặt chung chạy 24/7 không cần người trực. Ban quản lý xem lượt giặt và doanh thu từng máy trên một tài khoản.</p></div>
  <div class="card"><h3>Chung cư mini, căn hộ dịch vụ</h3><p>Đặt máy giặt, máy sấy ở sân thượng hay tầng trệt, cư dân tự giặt tự trả. Thêm một nguồn thu nhỏ mà ổn định.</p></div>
  <div class="card"><h3>Homestay, tiệm giặt tự phục vụ</h3><p>Khách ngắn ngày tự giặt, tự sấy. Nâng cấp máy giặt gia đình thành máy giặt tự thu tiền với chi phí thấp.</p></div>
</div>

<figure><img src="/media/site/thuc-te-2.jpg" alt="Khu giặt chung của nhà trọ dùng máy giặt quét mã QR TIKILA" loading="lazy"><figcaption>Khu giặt chung đã lắp TIKILA Smart Pay.</figcaption></figure>

<h2>Giặt tiết kiệm cho khách, có lãi cho chủ trọ</h2>
<p>Khách thuê được dùng máy giặt ngay trong khu trọ với giá rẻ hơn tiệm giặt ngoài, giặt lúc nào cũng được, trả đúng số lượt mình dùng. Chủ trọ tự đặt giá mỗi lượt giặt sao cho vừa tiết kiệm giặt cho khách, vừa đủ bù điện nước và có lãi. Máy giặt từ khoản chi trở thành một nguồn thu.</p>

<h2>Chủ trọ quản lý thế nào?</h2>
<ul>
  <li><b>Tiền về thẳng tài khoản</b> ngân hàng của chủ trọ sau mỗi lượt giặt.</li>
  <li><b>Xem doanh thu</b> và lượt giặt từng máy trên điện thoại, chia sẻ tài khoản xem cho người quản lý.</li>
  <li><b>Đổi giá</b> mỗi lượt giặt bất cứ lúc nào.</li>
  <li><b>Khởi động máy từ xa</b> khi khách cần hỗ trợ.</li>
</ul>

<h2>Chi phí bao nhiêu?</h2>
<p>Thiết bị từ <strong>2.690.000đ mỗi máy</strong>, đã gồm lắp đặt, và phí dịch vụ 35.000đ mỗi máy mỗi tháng. Xem đầy đủ ở <a href="/bang-gia/">bảng giá</a>. Máy giặt cũ vẫn lắp được, xem <a href="/huong-dan-lap-dat/">dòng máy tương thích</a>.</p>
""",
    "Giải pháp cho nhà trọ",
)

# ---------- 4. Hướng dẫn lắp đặt ----------
PAGES["/huong-dan-lap-dat/"] = page(
    "/huong-dan-lap-dat/",
    "Lắp đặt máy giặt tự động quét mã, máy tương thích | TIKILA",
    "Quy trình lắp thiết bị thanh toán QR TIKILA cho máy giặt nhà trọ: chuẩn bị Wi-Fi, dòng máy lồng đứng, lồng ngang, máy sấy tương thích, bảo hành 12 tháng.",
    "Hướng dẫn lắp đặt máy giặt tự động quét mã và dòng máy tương thích",
    "Thiết bị TIKILA Smart Pay luôn do kỹ thuật viên lắp tận nơi. Trang này giúp bạn biết cần chuẩn bị gì, máy nào lắp được và quy định bảo hành.",
    """
<h2>Quy trình lắp đặt</h2>
<ol class="steps">
  <li><b>Tư vấn và kiểm tra máy.</b> Bạn gửi ảnh mặt trước và tem thông số máy giặt qua Zalo. Kỹ thuật xác nhận máy lắp được và báo giá theo từng máy.</li>
  <li><b>Chốt đơn, đặt cọc 50%.</b> Nhân viên gọi điện xác nhận và hẹn lịch.</li>
  <li><b>Lắp đặt ngày hôm sau</b>, trong vòng 48 giờ sau khi chốt. Tỉnh xa sẽ hẹn lịch với kỹ thuật viên tại địa phương.</li>
  <li><b>Chạy thử và bàn giao.</b> Kỹ thuật cài giá, chương trình giặt, tài khoản nhận tiền và tài khoản xem doanh thu, rồi chạy thử tại chỗ.</li>
</ol>

<h2>Bạn cần chuẩn bị gì?</h2>
<ul>
  <li><b>Wi-Fi tại khu giặt.</b> Thiết bị cần Wi-Fi để hiện mã QR và xác nhận thanh toán. Sóng phải tới được chỗ đặt máy.</li>
  <li><b>Ổ điện và nguồn nước ổn định</b> như khi dùng máy bình thường.</li>
  <li><b>Chỗ đặt có mái che.</b> Thiết bị không chống nước, tránh mưa hắt trực tiếp.</li>
  <li><b>Tài khoản ngân hàng</b> để nhận tiền giặt.</li>
</ul>

<h2 id="tuong-thich">Dòng máy tương thích</h2>
<p>TIKILA Smart Pay lắp được cho <strong>hầu hết máy giặt phổ thông</strong>, cả máy cũ lẫn máy mới:</p>
<table>
  <tr><th>Loại máy</th><th>Lắp được</th><th>Ghi chú</th></tr>
  <tr><td>Máy giặt lồng đứng</td><td>Có</td><td>Thiết bị 2.690.000đ/máy</td></tr>
  <tr><td>Máy giặt lồng ngang</td><td>Có</td><td>Thiết bị 2.990.000đ/máy. 3 chương trình (nhanh, thường, chuyên sâu), một số model 4 đến 5</td></tr>
  <tr><td>Máy sấy</td><td>Có</td><td>Báo giá theo loại máy</td></tr>
</table>
<h3>Các dòng máy TIKILA đã lắp thực tế</h3>
<table>
  <tr><th>Hãng</th><th>Dòng máy</th></tr>
  <tr><td>LG</td><td>Máy giặt lồng ngang 9 kg; máy giặt lồng đứng 10 kg, 11 kg, 15 kg, 17 kg</td></tr>
  <tr><td>Aqua</td><td>Máy giặt lồng đứng và lồng ngang; máy sấy 7 kg</td></tr>
  <tr><td>Toshiba</td><td>Máy sấy 7 kg; máy giặt lồng đứng</td></tr>
  <tr><td>Samsung</td><td>Máy giặt lồng ngang</td></tr>
</table>
<p>Ngoài các dòng trên, <strong>hầu như mọi dòng máy giặt, máy sấy phổ thông trên thị trường đều gắn được</strong>. Nếu mua máy mới để kinh doanh, TIKILA khuyên dùng máy bền như <strong>LG truyền động trực tiếp (Inverter Direct Drive)</strong> vì chạy nhiều lượt mỗi ngày vẫn ổn định.</p>
<p>Chưa chắc máy của bạn có lắp được không? Gửi ảnh tem máy qua Zalo <a href="https://zalo.me/0776221555" rel="nofollow">miền Bắc 0776 221 555</a> hoặc <a href="https://zalo.me/0383838887" rel="nofollow">miền Nam 0383 838 887</a> để kỹ thuật kiểm tra miễn phí.</p>

<figure><img src="/media/site/thuc-te-3.jpg" alt="Máy giặt quét mã QR TIKILA lắp thực tế tại khu trọ" loading="lazy"><figcaption>Hình ảnh lắp đặt thực tế.</figcaption></figure>

<h2>Lưu ý quan trọng trước khi lắp</h2>
<ul>
  <li>Việc lắp cần can thiệp vào mạch điều khiển máy giặt, nên <strong>máy sẽ không còn bảo hành của hãng</strong>. Bù lại, thiết bị TIKILA được bảo hành 12 tháng.</li>
  <li>Sau này có thể tháo thiết bị ra. Chuyển thiết bị sang máy khác sẽ tính phí đi lại.</li>
</ul>

<h2 id="bao-hanh">Bảo hành và hỗ trợ kỹ thuật</h2>
<ul>
  <li><b>Bảo hành 12 tháng.</b> Kỹ thuật phản hồi trong 48 giờ, thường trong 24 giờ hoặc vài giờ.</li>
  <li><b>Sau bảo hành</b> sửa có tính phí, linh kiện dạng module nên chi phí thấp.</li>
  <li><b>Không bảo hành</b> khi thiết bị bị vào nước, sét đánh, chập điện hoặc thiên tai.</li>
</ul>

<h2>Máy không chạy? Kiểm tra nhanh</h2>
<p>Phần lớn sự cố đến từ thao tác, rất hiếm khi do ngân hàng hay cổng thanh toán:</p>
<ul>
  <li><b>Cửa máy lồng ngang chưa đóng kín:</b> đóng lại cho chặt rồi bấm Play.</li>
  <li><b>Cho quá nhiều đồ:</b> bớt đồ để máy cân bằng.</li>
  <li><b>Mất điện hoặc mất nước:</b> kiểm tra nguồn điện, van nước.</li>
  <li><b>Không hiện mã QR:</b> kiểm tra Wi-Fi ở khu giặt.</li>
</ul>
<p>Xem thêm ở trang <a href="/hoi-dap/">hỏi đáp</a> hoặc <a href="/lien-he/">liên hệ kỹ thuật</a>.</p>
""",
    "Hướng dẫn lắp đặt",
)

# ---------- 5. FAQ ----------
FAQ = [
    ("Máy giặt cũ có lắp thiết bị quét mã QR được không?",
     "Được. TIKILA Smart Pay gắn lên máy giặt đang có, cả lồng đứng lẫn lồng ngang, máy cũ hay máy mới, và lắp được cho máy sấy. Gửi ảnh tem máy qua Zalo để kỹ thuật kiểm tra trước."),
    ("Giá lắp máy giặt quét mã QR bao nhiêu?",
     "Thiết bị cho máy lồng đứng 2.690.000đ mỗi máy, máy lồng ngang 2.990.000đ mỗi máy, đã gồm công lắp đặt. Phí dịch vụ 35.000đ mỗi máy mỗi tháng, đóng theo gói 3, 6 hoặc 12 tháng. Gói 12 tháng chỉ 385.000đ mỗi máy (trả 11 tháng, dùng 12 tháng)."),
    ("Phí dịch vụ hằng tháng dùng để làm gì? Không đóng thì sao?",
     "Phí dịch vụ giữ cho hệ thống thanh toán, mã QR và trang xem doanh thu hoạt động. Nhân viên sẽ gọi báo khi gần đến hạn. Nếu không gia hạn, hệ thống tạm ngừng đến khi đóng phí."),
    ("Tiền giặt về tài khoản của ai?",
     "Tiền về thẳng tài khoản ngân hàng của chủ trọ qua cổng thanh toán đối tác. TIKILA không giữ tiền của bạn."),
    ("Có mất phí giao dịch khi khách thanh toán không?",
     "Nếu nhận tiền trực tiếp vào ngân hàng, cổng thanh toán payOS thu phí 1,5% mỗi giao dịch, khoản này không phải của TIKILA. Miễn phí 600 giao dịch đầu tiên khi nhận tiền qua ACB, MB, BIDV, Kiên Long Bank, OCB và MSB (Hàng Hải). Riêng Kiên Long Bank còn đăng ký thêm được từng gói 1.000 giao dịch miễn phí. Kỹ thuật sẽ tư vấn cách nhận tiền phù hợp."),
    ("Khách thuê có phải cài ứng dụng không?",
     "Không. Khách chỉ cần quét mã QR bằng ví điện tử hoặc app ngân hàng sẵn có trên điện thoại."),
    ("Có cần Wi-Fi không?",
     "Có. Thiết bị cần Wi-Fi tại khu giặt để hiện mã QR và xác nhận thanh toán."),
    ("Bao lâu thì lắp xong?",
     "Sau khi chốt đơn và đặt cọc 50%, kỹ thuật lắp ngày hôm sau, trong vòng 48 giờ. Tỉnh xa sẽ hẹn lịch với kỹ thuật viên tại địa phương."),
    ("TIKILA lắp ở những tỉnh nào?",
     "TIKILA lắp gần như toàn quốc, mạnh nhất ở TP.HCM, Bình Dương, Đồng Nai và phần lớn các tỉnh miền Bắc như Bắc Ninh, Bắc Giang, Hà Nội."),
    ("Bảo hành thế nào?",
     "Thiết bị bảo hành 12 tháng. Kỹ thuật phản hồi trong 48 giờ, thường trong 24 giờ. Sau bảo hành sửa có tính phí, linh kiện dạng module nên chi phí thấp. Không bảo hành khi vào nước, sét đánh, chập điện, thiên tai."),
    ("Lắp thiết bị có ảnh hưởng bảo hành của hãng máy giặt không?",
     "Có. Việc lắp cần can thiệp mạch máy giặt nên máy sẽ không còn bảo hành hãng. Vì vậy TIKILA khuyên dùng máy bền như LG truyền động trực tiếp."),
    ("Tôi có tự đổi giá mỗi lượt giặt được không?",
     "Được. Chủ trọ tự đặt và đổi giá mỗi lượt giặt bất cứ lúc nào, xem doanh thu và khởi động máy từ xa."),
    ("Có trả góp không? Có hóa đơn không?",
     "TIKILA không bán trả góp. Mỗi đơn đều có hợp đồng mua bán và hóa đơn đầy đủ."),
    ("Máy không chạy sau khi thanh toán thì làm sao?",
     "Thường do cửa máy lồng ngang chưa đóng kín (đóng lại rồi bấm Play), cho quá nhiều đồ, hoặc mất điện, mất nước. Nếu vẫn không chạy, gọi kỹ thuật TIKILA để được hỗ trợ."),
    ("Sau này tôi có tháo thiết bị ra được không?",
     "Được. Thiết bị có thể tháo ra. Chuyển sang máy khác sẽ tính phí đi lại của kỹ thuật."),
]
PAGES["/hoi-dap/"] = page(
    "/hoi-dap/",
    "Hỏi đáp máy giặt quét mã QR: giá, bảo hành | TIKILA",
    "Giải đáp câu hỏi thường gặp về máy giặt tự động quét mã QR TIKILA: giá theo từng máy, phí dịch vụ, tiền về tài khoản nào, bảo hành 12 tháng, thời gian lắp đặt.",
    "Hỏi đáp về máy giặt tự động quét mã QR",
    "Những câu chủ trọ hỏi nhiều nhất trước khi lắp TIKILA Smart Pay, đặc biệt về giá và bảo hành.",
    faq_html(FAQ) + """
<p>Chưa thấy câu trả lời? Xem <a href="/bang-gia/">bảng giá</a>, <a href="/huong-dan-lap-dat/">hướng dẫn lắp đặt</a> hoặc <a href="/lien-he/">liên hệ TIKILA</a>.</p>""",
    "Hỏi đáp",
    extra_ld=[faq_ld(FAQ)],
)

# ---------- 6. Liên hệ ----------
PAGES["/lien-he/"] = page(
    "/lien-he/",
    "Liên hệ lắp máy giặt tự động quét mã QR toàn quốc | TIKILA",
    "Liên hệ TIKILA Smart Pay để được tư vấn, báo giá và lắp máy giặt quét mã QR tận nơi. Zalo miền Bắc 0776 221 555, miền Nam 0383 838 887. Lắp đặt toàn quốc.",
    "Liên hệ TIKILA, lắp máy giặt tự động toàn quốc",
    "Tư vấn miễn phí, báo giá theo từng máy. Kỹ thuật viên lắp tận nơi ngày hôm sau khi chốt đơn.",
    """
<div class="grid two">
  <div class="card"><h3>Miền Bắc</h3><p class="big"><a href="tel:0776221555">0776 221 555</a></p><p>Gọi hoặc nhắn <a href="https://zalo.me/0776221555" rel="nofollow">Zalo</a>. Bắc Ninh, Bắc Giang, Hà Nội và các tỉnh phía Bắc.</p></div>
  <div class="card"><h3>Miền Nam</h3><p class="big"><a href="tel:0383838887">0383 838 887</a></p><p>Gọi hoặc nhắn <a href="https://zalo.me/0383838887" rel="nofollow">Zalo</a>. TP.HCM, Bình Dương, Đồng Nai và các tỉnh phía Nam.</p></div>
</div>
<h2>Văn phòng</h2>
<div class="grid two">
  <div class="card"><h3>TP. Hồ Chí Minh</h3><p>153/10 Thạnh Xuân 25, phường Thới An, TP. Hồ Chí Minh</p></div>
  <div class="card"><h3>Hà Nội</h3><p>Số 19, ngõ 240 Âu Cơ, Tây Hồ, Hà Nội</p></div>
</div>
<p><b>Giờ làm việc:</b> 8:30 đến 18:00, thứ Hai đến thứ Bảy.</p>
<p>Bạn cũng có thể nhắn tin qua <a href="https://www.facebook.com/profile.php?id=100076597380553" rel="noopener">Fanpage Máy giặt tự động</a> hoặc <a href="/#lien-he">để lại số điện thoại trên trang chủ</a>, nhân viên sẽ gọi lại.</p>

<h2>Lắp đặt toàn quốc</h2>
<p>TIKILA có đội kỹ thuật ở cả miền Bắc và miền Nam, lắp gần như toàn quốc. Khu vực phục vụ nhanh nhất:</p>
<ul>
  <li><b>Miền Nam:</b> TP.HCM, Bình Dương, Đồng Nai.</li>
  <li><b>Miền Bắc:</b> Bắc Ninh, Bắc Giang và phần lớn các tỉnh miền Bắc, nhiều khu trọ gần khu công nghiệp đang dùng.</li>
  <li><b>Tỉnh xa:</b> nhân viên gọi lại để hẹn lịch với kỹ thuật viên tại địa phương.</li>
</ul>

<h2>Khi liên hệ, bạn nên chuẩn bị</h2>
<ul>
  <li>Số máy giặt, máy sấy cần lắp và loại máy (lồng đứng hay lồng ngang).</li>
  <li>Ảnh mặt trước và tem thông số máy.</li>
  <li>Địa chỉ khu trọ và khu giặt đã có Wi-Fi chưa.</li>
</ul>
<p>Xem trước <a href="/bang-gia/">bảng giá</a> và <a href="/huong-dan-lap-dat/">quy trình lắp đặt</a>.</p>

<h2>Tuyển dụng</h2>
<p>TIKILA đang tuyển <b>nhân viên lắp đặt tại TP.HCM</b>: chịu khó, đi lại nhiều, được đào tạo từ đầu. Gọi số miền Nam để ứng tuyển.</p>
""",
    "Liên hệ",
    extra_ld=[{
        "@type": "ContactPage", "url": f"{SITE}/lien-he/",
        "about": {"@id": f"{SITE}/#org", "@type": "Organization", "name": "TIKILA Smart Pay",
                  "hoursAvailable": {"@type": "OpeningHoursSpecification",
                                     "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"],
                                     "opens": "08:30", "closes": "18:00"},
                  "address": [
                      {"@type": "PostalAddress", "streetAddress": "153/10 Thạnh Xuân 25, phường Thới An",
                       "addressLocality": "TP. Hồ Chí Minh", "addressCountry": "VN"},
                      {"@type": "PostalAddress", "streetAddress": "Số 19, ngõ 240 Âu Cơ",
                       "addressLocality": "Tây Hồ, Hà Nội", "addressCountry": "VN"}]},
    }],
    cta=False,
)

for slug, content in PAGES.items():
    d = os.path.join(OUT, slug.strip("/"))
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
        f.write(content)

# sitemap
urls = [("/", "1.0", "weekly")] + [(s, "0.8", "monthly") for s in PAGES] + [("/chinh-sach-quyen-rieng-tu/", "0.3", "yearly")]
sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for u, p, c in urls:
    sm.append(f"  <url><loc>{SITE}{u}</loc><lastmod>{TODAY}</lastmod><changefreq>{c}</changefreq><priority>{p}</priority></url>")
sm.append("</urlset>\n")
with open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8") as f:
    f.write("\n".join(sm))
print("ok", list(PAGES))
