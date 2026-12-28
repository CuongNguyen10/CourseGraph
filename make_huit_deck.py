from pathlib import Path
from zipfile import ZipFile
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.dml.color import RGBColor

ROOT = Path(r"D:\CourseGraph")
TEMPLATE = Path(r"C:\Users\PC\Downloads\vie_16x9_slide-nhan-dien-huit.pptx")
ASSETS = ROOT / ".coursegraph_assets"
OUT = ROOT / "Bao_cao_CourseGraph_HUIT.pptx"

BLUE = RGBColor(0x16, 0x65, 0xA5)
NAVY = RGBColor(0x10, 0x2F, 0x47)
TEAL = RGBColor(0x1D, 0x7E, 0x72)
GRAY = RGBColor(0x4F, 0x5F, 0x68)
PALE = RGBColor(0xEE, 0xF5, 0xF9)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
FONT = "Arial"

prs = Presentation(str(TEMPLATE))

def clear_slide(slide):
    # Keep the original slide layout, master, theme and HUIT background/header/footer.
    tree = slide.shapes._spTree
    for shape in list(slide.shapes):
        tree.remove(shape._element)

def set_run(run, size, color, bold=False, font=FONT):
    run.font.name = font
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = color

def add_text(slide, text, x, y, w, h, size, color=GRAY, bold=False,
             align=PP_ALIGN.LEFT, valign=MSO_ANCHOR.MIDDLE):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.clear()
    tf.word_wrap = True
    tf.margin_left = Inches(.02)
    tf.margin_right = Inches(.02)
    tf.margin_top = Inches(.01)
    tf.margin_bottom = Inches(.01)
    tf.vertical_anchor = valign
    for i, line in enumerate(text.split("\n")):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = line
        p.alignment = align
        p.space_before = Pt(0)
        p.space_after = Pt(0)
        p.line_spacing = 1.0
        for r in p.runs:
            set_run(r, size, color, bold)
    return box

def add_title(slide, text, center=False):
    return add_text(slide, text, 1.45, .78, 10.45, .53, 27, BLUE, True,
                    PP_ALIGN.CENTER if center else PP_ALIGN.LEFT)

def add_body(slide, lines, y=1.36, size=18, center=False, height=.62):
    return add_text(slide, "\n".join(lines), 1.55, y, 10.25, height, size, NAVY,
                    False, PP_ALIGN.CENTER if center else PP_ALIGN.LEFT)

def add_picture_fit(slide, filename, x, y, w, h, border=True):
    path = ASSETS / filename
    if not path.exists():
        raise FileNotFoundError(path)
    pic = slide.shapes.add_picture(str(path), Inches(x), Inches(y), width=Inches(w), height=Inches(h))
    iw, ih = pic.image.size
    image_ar = iw / ih
    box_ar = w / h
    if image_ar > box_ar:
        visible = box_ar / image_ar
        pic.crop_left = pic.crop_right = (1 - visible) / 2
    elif image_ar < box_ar:
        visible = image_ar / box_ar
        pic.crop_top = pic.crop_bottom = (1 - visible) / 2
    if border:
        frame = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x-.035), Inches(y-.035), Inches(w+.07), Inches(h+.07))
        frame.fill.background()
        frame.line.color.rgb = RGBColor(0xCE, 0xDC, 0xE5)
        frame.line.width = Pt(1.1)
        # Put the frame under the picture.
        slide.shapes._spTree.remove(frame._element)
        slide.shapes._spTree.insert(list(slide.shapes._spTree).index(pic._element), frame._element)
    return pic

def add_notes(slide, text):
    try:
        slide.notes_slide.notes_text_frame.text = text
    except Exception:
        pass

def plain_slide(index):
    slide = prs.slides[index - 1]
    clear_slide(slide)
    return slide

# 1 — Cover
s = plain_slide(1)
add_text(s, "COURSEGRAPH", 1.45, 1.34, 10.45, .75, 36, BLUE, True, PP_ALIGN.CENTER)
add_text(s, "Mạng lưới môn học & điều kiện tiên quyết", 1.5, 2.18, 10.35, .65, 25, NAVY, True, PP_ALIGN.CENTER)
add_text(s, "Tìm hiểu Neo4j Bloom • Đồ án môn học • Nhóm 14", 1.6, 3.06, 10.15, .48, 17, GRAY, False, PP_ALIGN.CENTER)
add_picture_fit(s, "image12.png", 3.4, 3.78, 6.55, 2.36)
add_notes(s, "Mở đầu: đề tài kết hợp tìm hiểu Neo4j Bloom với xây dựng ứng dụng CourseGraph để tra cứu mạng lưới môn học và điều kiện tiên quyết. Nhóm thực hiện gồm Nguyễn Hoài Nam, Trần Ngọc Bích và Nguyễn Lê Duy Cương; GVHD ThS. Trần Thị Vân Anh.")

# 2 — Chapter 1: problem and scope
s = plain_slide(2)
add_title(s, "CHƯƠNG 1 | BÀI TOÁN & PHẠM VI")
add_body(s, ["Tiên quyết tạo thành chuỗi nhiều cấp; danh sách môn khó cho thấy đường học.",
             "CourseGraph mô hình hóa quan hệ để tra cứu, kiểm tra và gợi ý."], height=.74, size=17)
add_picture_fit(s, "image2.png", 2.2, 2.3, 8.9, 4.25)
add_notes(s, "Nêu vấn đề: một môn có thể phụ thuộc nhiều môn trước đó và lại mở ra nhiều môn sau. Khi chuỗi dài, bảng danh mục khó giải thích thứ tự học. Phạm vi đồ án gồm dữ liệu môn học, sinh viên, giảng viên, khoa, học kỳ và chương trình đào tạo. Bloom là công cụ khám phá; CourseGraph là ứng dụng nghiệp vụ riêng.")

# 3 — Chapter 1: Bloom and Browser roles
s = plain_slide(3)
add_title(s, "CHƯƠNG 1 | BLOOM, BROWSER, COURSEGRAPH")
add_body(s, ["Bloom: Search • Expand • Filter • Perspective",
             "Browser chạy Cypher; CourseGraph quản lý nghiệp vụ."], height=.7, size=18)
add_picture_fit(s, "image3.png", 2.35, 2.35, 3.35, 3.95)
add_picture_fit(s, "image5.png", 6.1, 2.35, 4.9, 3.95)
add_notes(s, "Phân biệt ba thành phần: Neo4j Database lưu dữ liệu; Browser phù hợp chạy và đối chiếu Cypher; Bloom hỗ trợ khám phá trực quan bằng Scene và Perspective; CourseGraph cung cấp API, phân quyền, tra cứu và cập nhật. Ảnh trong báo cáo minh họa giao diện/kịch bản; khi báo cáo cần xác nhận kết nối Bloom trên máy demo trước khi nói là đã chạy trực tiếp.")

# 4 — Chapter 2: graph model
s = plain_slide(4)
add_title(s, "CHƯƠNG 2 | MÔ HÌNH DỮ LIỆU ĐỒ THỊ")
add_body(s, ["A —TIEN_QUYET_CHO→ B: hoàn thành A trước B."], height=.42, size=18)
add_picture_fit(s, "image4.png", 2.15, 2.03, 9.05, 4.43)
add_notes(s, "Mô hình thuộc tính dùng MonHoc làm nút cùng các nút SinhVien, GiangVien, Khoa, HocKy, ChuongTrinhDaoTao. Chiều của TIEN_QUYET_CHO thống nhất giữa sơ đồ, API, CSV và truy vấn. Các quan hệ đào tạo và lịch sử học tập hỗ trợ lọc theo chương trình/học kỳ.")

# 5 — Chapter 2: normalized dataset
s = plain_slide(5)
add_title(s, "CHƯƠNG 2 | DỮ LIỆU SAU CHUẨN HÓA")
add_body(s, ["210 nút • 1.568 cạnh duy nhất", "6 nhãn nghiệp vụ • 12 loại quan hệ"], y=1.34, height=.66, size=19, center=True)
add_picture_fit(s, "image12.png", 2.55, 2.24, 8.25, 4.15)
add_notes(s, "Dữ liệu nguồn có 220 dòng thực thể và 2.368 dòng quan hệ. Chuẩn hóa còn 210 nút và 1.568 cạnh duy nhất: loại 10 dòng học kỳ trùng và 800 dòng quan hệ trùng. Có thể nhấn mạnh rằng đối chiếu dựa trên số lượng và mã băm canonical, không chỉ dựa vào tổng dòng.")

# 6 — Chapter 3: Cypher query evidence
s = plain_slide(6)
add_title(s, "CHƯƠNG 3 | TRUY VẤN CYPHER")
add_body(s, ["MH005 → MH006 • MH013 • MH016", "Chuỗi tiên quyết dài nhất: 6 cạnh"], height=.68, size=19, center=True)
add_picture_fit(s, "image5.png", 2.1, 2.28, 9.15, 4.25)
add_notes(s, "Minh họa truy vấn dạng bảng trong Neo4j Browser. Kết quả nâng cao trên bộ dữ liệu chuẩn hóa cho thấy MH005 có ba môn phụ thuộc trực tiếp: MH006, MH013 và MH016. Một truy vấn khác tìm chuỗi tiên quyết dài nhất dài 6 cạnh. Nêu rõ các truy vấn có lọc độ sâu/kết quả lặp theo yêu cầu từng câu hỏi.")

# 7 — Chapter 3: eligibility/recommendations
s = plain_slide(7)
add_title(s, "CHƯƠNG 3 | GỢI Ý THEO TOÀN BỘ CHUỖI")
add_body(s, ["Kiểm tra tiên quyết trực tiếp và gián tiếp.",
             "DA_HOC được giả định là đã hoàn thành đạt."], height=.68, size=18, center=True)
add_picture_fit(s, "image13.png", 2.3, 2.28, 8.75, 4.2)
add_notes(s, "Hệ thống lấy lịch sử đã học/đang học, môn mở và chương trình/học kỳ đã chọn để lọc gợi ý. Điều kiện phải thỏa cả tiên quyết trực tiếp lẫn gián tiếp. Giới hạn dữ liệu: nguồn hiện không có điểm, thời điểm học hay thông tin công nhận tương đương, nên DA_HOC là giả định đạt của bộ dữ liệu demo.")

# 8 — Chapter 5: app
s = plain_slide(8)
add_title(s, "CHƯƠNG 5 | ỨNG DỤNG COURSEGRAPH")
add_body(s, ["Tra cứu • đồ thị • gợi ý • quản trị danh mục"], height=.4, size=18, center=True)
add_picture_fit(s, "image10.png", 2.3, 2.05, 8.75, 4.55)
add_notes(s, "Giới thiệu màn hình tổng quan và các khu vực chức năng. Ứng dụng hỗ trợ tra cứu, lọc danh mục, xem mạng lưới, gợi ý môn và các chức năng quản trị theo quyền. Hình lấy từ báo cáo đồ án.")

# 9 — Chapter 4: data operations and recovery
s = plain_slide(9)
add_title(s, "CHƯƠNG 4 | NHẬP/XUẤT & KHÔI PHỤC")
add_body(s, ["CSV: xem trước → kiểm tra → xác nhận nhập/xuất.",
             "Dump: khôi phục riêng → đối chiếu số lượng và mã băm."], height=.68, size=18, center=True)
add_picture_fit(s, "image6.png", 2.5, 2.24, 8.35, 4.2)
add_notes(s, "Quy trình nhập kiểm tra đủ bộ tệp, cột, kiểu, dòng trùng, xung đột thuộc tính, đầu cạnh và chu trình. Sao lưu gồm manifest, bản dump và kiểm tra kích thước/mã kiểm tra. Khôi phục phải thực hiện trên database riêng, sau đó so số lượng và hash; tránh restore thử trên database chính.")

# 10 — Chapter 5: architecture and roles
s = plain_slide(10)
add_title(s, "CHƯƠNG 5 | KIẾN TRÚC & PHÂN QUYỀN")
add_body(s, ["React/TypeScript → Express API → Neo4j Bolt",
             "ADMIN/VIEWER • kiểm tra quyền tại API"], height=.66, size=18, center=True)
add_picture_fit(s, "image7.png", 2.25, 2.25, 8.85, 3.87)
add_notes(s, "Kiến trúc gồm giao diện React + TypeScript, API Express + TypeScript, neo4j-driver và Neo4j. Trình duyệt chỉ gọi API; máy chủ kiểm tra dữ liệu, quyền và giao dịch. Báo cáo mô tả scrypt + salt, cookie HttpOnly, CSRF/Origin và chặn quyền ghi của VIEWER. Chỉ khẳng định trạng thái Render/Aura nếu kiểm tra được đúng URL và readiness tại buổi báo cáo.")

# 11 — Chapter 6: test results
s = plain_slide(11)
add_title(s, "CHƯƠNG 6 | KIỂM THỬ & ĐÁNH GIÁ")
add_picture_fit(s, "image10.png", 2.05, 2.15, 6.35, 4.1)
add_text(s, "12/12 ca kiểm thử đạt\nKhôi phục: số lượng + mã băm khớp", 8.75, 3.0, 2.85, 1.25, 17, BLUE, True, PP_ALIGN.CENTER)
add_notes(s, "Tổng hợp bốn nhóm kiểm thử: tài khoản/phân quyền, danh mục/liên kết, mạng lưới/gợi ý và nhập xuất/khôi phục. Báo cáo tổng hợp 12 ca, 12 đạt, 0 không đạt. Ca khôi phục đối chiếu 210 nút, 1.568 cạnh và canonical hash với manifest. Nêu đây là kết quả theo bằng chứng/đồ án được chuẩn bị.")

# 12 — Conclusion and future directions
s = plain_slide(12)
add_title(s, "KẾT LUẬN & HƯỚNG PHÁT TRIỂN")
add_body(s, ["Đồ thị làm rõ chuỗi tiên quyết; CourseGraph hỗ trợ tra cứu và gợi ý.",
             "Tiếp theo: điểm, tương đương môn, lịch mở và lộ trình theo thời gian."], height=.74, size=18, center=True)
add_picture_fit(s, "image12.png", 2.55, 2.42, 8.25, 3.95)
add_notes(s, "Kết luận: đồ án đi từ mô hình hóa dữ liệu đến truy vấn, ứng dụng và quy trình vận hành. Hướng phát triển hợp lý là bổ sung dữ liệu điểm/thời gian học, quy tắc công nhận tương đương, lịch môn mở theo kỳ và gợi ý lộ trình nhiều kỳ; cần dữ liệu nguồn đáng tin cậy trước khi tự động đưa ra khuyến nghị.")

# 13 — Group contribution table
s = plain_slide(13)
add_title(s, "PHÂN CÔNG & ĐÁNH GIÁ ĐÓNG GÓP")
rows, cols = 4, 4
tbl_shape = s.shapes.add_table(rows, cols, Inches(1.5), Inches(1.7), Inches(10.35), Inches(3.95))
table = tbl_shape.table
for j, width in enumerate([1.85, 5.0, 1.65, 1.85]):
    table.columns[j].width = Inches(width)
headers = ["Thành viên", "Nhiệm vụ chính", "Đánh giá", "Hoàn thành"]
data = [
    ["Nguyễn Hoài Nam\n2001230530", "Ứng dụng/API • Cypher • nhập/xuất & backup", "Phụ trách triển khai và đối chiếu", "100%*"],
    ["Trần Ngọc Bích\n2001230054", "Nghiệp vụ • mô hình đồ thị • ràng buộc & dữ liệu", "Phụ trách thiết kế CSDL", "100%*"],
    ["Nguyễn Lê Duy Cương\n2001230069", "Bloom • Perspective • tìm kiếm & trực quan hóa", "Phụ trách công cụ Bloom", "100%*"],
]
for i in range(rows):
    table.rows[i].height = Inches(.72 if i == 0 else 1.07)
    for j in range(cols):
        cell = table.cell(i,j)
        cell.margin_left = Inches(.09)
        cell.margin_right = Inches(.09)
        cell.margin_top = Inches(.06)
        cell.margin_bottom = Inches(.06)
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        cell.fill.solid()
        cell.fill.fore_color.rgb = BLUE if i == 0 else (PALE if i % 2 else WHITE)
        cell.text = headers[j] if i == 0 else data[i-1][j]
        for p in cell.text_frame.paragraphs:
            p.alignment = PP_ALIGN.CENTER if (i == 0 or j in (2,3)) else PP_ALIGN.LEFT
            for run in p.runs:
                set_run(run, 14 if i == 0 else (13 if j == 1 else 12), WHITE if i == 0 else NAVY, i == 0 or j == 0)
        for edge in ("lnL", "lnR", "lnT", "lnB"):
            pass
add_text(s, "*Tỷ lệ theo báo cáo hiện tại; nhóm cần xác nhận trước buổi trình bày.", 1.65, 5.87, 10.1, .45, 13, GRAY, False, PP_ALIGN.CENTER)
add_notes(s, "Bảng tóm tắt công việc như đã ghi trong báo cáo: Nguyễn Hoài Nam triển khai ứng dụng, môi trường/kiểm thử, truy vấn, nhập xuất/sao lưu/khôi phục và tổng hợp báo cáo; Trần Ngọc Bích phân tích nghiệp vụ, thiết kế mô hình, ràng buộc/chỉ mục và nhập liệu; Nguyễn Lê Duy Cương chuẩn bị Bloom, Perspective, tìm kiếm và trực quan hóa. Báo cáo ghi 100% cho cả ba thành viên; cần xác nhận lại tỷ lệ và căn cứ với nhóm trước khi trình bày.")

# 14 — Final slide must be the live demo
s = plain_slide(14)
add_title(s, "DEMO CUỐI | COURSEGRAPH", center=True)
add_body(s, ["Đăng nhập → tìm MH005 → mở đồ thị", "Gợi ý học tập → kiểm tra quyền & dữ liệu"], y=1.37, height=.7, size=18, center=True)
add_picture_fit(s, "image12.png", 2.25, 2.35, 8.85, 4.25)
add_notes(s, "Kịch bản demo cuối: 1) đăng nhập đúng vai trò; 2) tìm MH005 và mở đồ thị; 3) chỉ ra liên kết tiên quyết; 4) mở gợi ý học tập và giải thích cách kiểm tra cả tiên quyết nhiều cấp; 5) nếu còn thời gian, so sánh VIEWER với ADMIN hoặc chuyển sang Browser/Bloom đã được xác nhận sẵn. Nếu Bloom không kết nối được thì chuyển ngay sang minh chứng Browser và nêu đúng phạm vi.")

prs.save(str(OUT))

# Restore the source HUIT master/layout/theme and original template media byte-for-byte.
rebuilt = OUT.with_suffix(".rebuild.pptx")
with ZipFile(TEMPLATE, "r") as source_zip, ZipFile(OUT, "r") as out_zip, ZipFile(rebuilt, "w") as rebuilt_zip:
    source_names = set(source_zip.namelist())
    restore_prefixes = ("ppt/slideMasters/", "ppt/slideLayouts/", "ppt/theme/")
    for info in out_zip.infolist():
        name = info.filename
        use_source = name.startswith(restore_prefixes) and name in source_names
        # Source media is the HUIT header/footer and template artwork; new project
        # screenshots have distinct media names and remain from the generated deck.
        use_source = use_source or (name.startswith("ppt/media/") and name in source_names)
        data = source_zip.read(name) if use_source else out_zip.read(name)
        rebuilt_zip.writestr(info, data)
rebuilt.replace(OUT)
print(OUT)
print(f"slides={len(prs.slides)}")
