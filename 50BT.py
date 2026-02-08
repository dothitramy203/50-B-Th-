import streamlit as st
import random

# --- 1. DỮ LIỆU (Giống hệt bài của My) ---
radicals_data = {

    # Nhóm 1-10: Cơ bản & Quan hệ
    "亻": ["Nhân (Người)", "인 (In)", "你 (nǐ - bạn)", "Hình ảnh một người đang đứng thẳng vững chãi."],
    "女": ["Nữ (Phụ nữ)", "녀 (Nyeo)", "妈 (mā - mẹ)", "Người phụ nữ đang ngồi khép nép đầy nữ tính."],
    "纟": ["Mịch (Tơ sợi/Vải)", "사 (Sa)", "红 (hóng - đỏ)", "Cuộn tơ sợi thắt nút - bộ 'ruột' của Tiệm vải Trà My."],
    "贝": ["Bối (Tiền bạc/Vỏ sò)", "패 (Pae)", "贵 (guì - đắt)", "Vỏ sò - loại 'tiền' cổ nhất mà dân kế toán phải biết."],
    "氵": ["Thủy (Nước)", "수 (Su)", "洗 (xǐ - rửa)", "Ba giọt nước bắn ra khi bạn rửa vải."],
    "口": ["Khẩu (Cái miệng)", "구 (Gu)", "吃 (chī - ăn)", "Hình chiếc miệng đang mở ra để ăn hoặc nói."],
    "心": ["Tâm (Tim/Tình cảm)", "심 (Sim)", "想 (xiǎng - nhớ/muốn)", "Hình quả tim với các tâm thất, tâm nhĩ."],
    "扌": ["Thủ (Cái tay)", "수 (Su)", "打 (dǎ - đánh/quẹt thẻ)", "Bàn tay đang cử động làm việc."],
    "日": ["Nhật (Mặt trời/Ngày)", "일 (Il)", "明 (míng - sáng)", "Vầng mặt trời tròn với tia sáng ở giữa."],
    "木": ["Mộc (Cây/Gỗ)", "목 (Mok)", "桌 (zhuō - cái bàn)", "Cái cây có cành bên trên và rễ bám đất."],

    # Nhóm 11-18: Thiên nhiên & Địa điểm
    "囗": ["Vi (Vây quanh)", "인 (In)", "国 (guó - quốc gia)", "Bốn bức tường bao quanh bảo vệ lãnh thổ."],
    "宀": ["Miên (Mái nhà)", "면 (Myeon)", "家 (jiā - nhà/gia đình)", "Mái nhà có ống khói phía trên."],
    "土": ["Thổ (Đất)", "토 (To)", "地 (dì - đất/Đồng Nai)", "Một đống đất nằm trên mặt đất phẳng."],
    "艹": ["Thảo (Cỏ/Hoa lá)", "초 (Cho)", "茶 (chá - trà/tốt cho da)", "Hai mầm cỏ xanh mọc lên từ đất."],
    "山": ["Sơn (Núi)", "산 (San)", "岁 (suì - tuổi/bé 5 tuổi)", "Ba đỉnh núi nhấp nhô giữa trời Đồng Nai."],
    "石": ["Thạch (Đá)", "석 (Seok)", "码 (mǎ - mã code Python)", "Tảng đá nằm dưới chân núi."],
    "门": ["Môn (Cánh cửa)", "문 (Mun)", "问 (wèn - hỏi/trao đổi)", "Hai cánh cửa gỗ cổ xưa mở ra."],
    "广": ["Nghiễm (Mái nhà lớn)", "광 (Gwang)", "店 (diàn - tiệm vải)", "Ngôi nhà rộng lớn xây dựa vào vách núi."],

    # Nhóm 19-27: Di chuyển & Hành động
    "彳": ["Xích (Bước chân trái)", "척 (Cheok)", "行 (xíng - được/ngân hàng)", "Hình ảnh chân trái đang bước lên trước."],
    "辶": ["Sước (Chạy/Đi bộ)", "착 (Chak)", "近 (jìn - gần)", "Bàn chân lướt đi trên đường cong."],
    "讠": ["Ngôn (Lời nói)", "언 (Eon)", "说 (shuō - nói)", "Lời nói phát ra từ miệng rành mạch."],
    "刂": ["Đao (Con dao/Cắt)", "도 (Do)", "切 (qiē - cắt vải)", "Con dao sắc bén đứng thẳng sẵn sàng cắt."],
    "力": ["Lực (Sức mạnh)", "력 (Ryeok)", "男 (nán - nam giới)", "Cái cày cần sức lực để cày ruộng."],
    "又": ["Hựu (Lại/Cái tay)", "우 (U)", "对 (duì - đúng/đối chiếu)", "Bàn tay nắm lại, thực hiện lại lần nữa."],
    "戈": ["Qua (Binh khí)", "과 (Gwa)", "我 (wǒ - tôi)", "Cây giáo sắc nhọn để bảo vệ bản thân."],
    "走": ["Tẩu (Đi/Chạy)", "주 (Ju)", "起 (qǐ - thức dậy/bắt đầu)", "Người đang sải bước chân chạy nhanh."],
    "攵": ["Phác (Đánh khẽ/Dạy)", "복 (Bok)", "放 (fàng - buông/để xuống)", "Tay cầm roi nhỏ đánh khẽ để răn dạy."],

    # Nhóm 28-32: Cơ thể & Sức khỏe
    "月": ["Nguyệt (Trăng/Thịt)", "월 (Wol)", "肥 (féi - béo/dinh dưỡng)", "Vầng trăng khuyết hoặc miếng thịt tươi."],
    "目": ["Mục (Mắt)", "목 (Mok)", "看 (kàn - nhìn ảnh)", "Con mắt nằm ngang với con ngươi ở giữa."],
    "足": ["Túc (Chân)", "족 (Jok)", "跑 (pǎo - chạy bộ)", "Hình dáng cái chân từ đùi xuống bàn chân."],
    "耳": ["Nhĩ (Tai)", "이 (I)", "闻 (wén - nghe thấy)", "Cái tai với các vành tai để thu nhận âm thanh."],
    "疒": ["Nạch (Bệnh tật)", "녁 (Nyeok)", "病 (bìng - bị bệnh)", "Người ốm nằm trên giường dưới mái che."],

    # Nhóm 33-44: Đồ dùng & Đo lường
    "巾": ["Cân (Khăn/Vải)", "건 (Geon)", "帮 (bāng - giúp khách)", "Chiếc khăn tay đang treo trên giá đỡ."],
    "衤": ["Y (Quần áo)", "의 (Ui)", "衬 (chèn - áo sơ mi)", "Hình dáng cái áo với cổ và hai vạt dài."],
    "矢": ["Thi (Mũi tên)", "시 (Si)", "短 (duǎn - ngắn)", "Mũi tên sắc nhọn bắn đi trúng đích."],
    "竹": ["Trúc (Tre/Trúc)", "죽 (Juk)", "笔 (bǐ - cây bút)", "Hai cành tre rủ lá xuống xanh mướt."],
    "米": ["Mễ (Gạo)", "미 (Mi)", "粉 (fěn - phấn/hồng)", "Những hạt gạo rơi ra khi đập lúa."],
    "斤": ["Cân (Cái rìu/Cân)", "근 (Geun)", "近 (jìn - gần)", "Cái rìu dùng để chặt gỗ hoặc cân trọng lượng."],
    "车": ["Xa (Xe cộ)", "차 (Cha)", "轮 (lún - bánh xe)", "Cái xe có trục và hai bánh lăn tròn."],
    "钅": ["Kim (Vàng/Kim loại)", "금 (Geum)", "钱 (qián - tiền)", "Khoáng sản lấp lánh ẩn trong lòng đất."],
    "酉": ["Dậu (Rượu/Lên men)", "유 (Yu)", "配 (pèi - phối đồ)", "Hũ rượu đang đậy nắp để lên men."],
    "里": ["Lý (Dặm/Làng)", "리 (Ri)", "量 (liàng - số lượng)", "Đất ruộng (Điền) của làng xóm (Thổ)."],
    "页": ["Hiệt (Đầu/Trang)", "혈 (Hyeol)", "题 (tí - đề thi)", "Cái đầu người hoặc một trang giấy trắng."],
    "欠": ["Khiếm (Nợ/Thiếu)", "흠 (Heum)", "欢 (huān - vui vẻ)", "Người đang há miệng thở hoặc ngáp vì thiếu ngủ."],

    # Nhóm 45-50: Khác
    "火": ["Hỏa (Lửa)", "화 (Hwa)", "点 (diǎn - giờ/điểm)", "Ngọn lửa đang cháy bùng cháy điên cuồng."],
    "饣": ["Thực (Ăn uống)", "식 (Sik)", "饭 (fàn - cơm)", "Đồ ăn đựng trong bát có nắp đậy."],
    "风": ["Phong (Gió)", "풍 (Pung)", "飘 (piāo - bay bổng)", "Gió thổi mạnh làm vạn vật rung chuyển."],
    "禾": ["Hòa (Lúa)", "화 (Hwa)", "科 (kē - khoa học)", "Cây lúa chín trĩu bông rủ xuống."],
    "虫": ["Trùng (Sâu bọ)", "충 (Chung)", "虽 (suī - mặc dù)", "Con sâu nhỏ đang bò dưới mặt đất."],
    "礻": ["Thị (Cầu chúc/Thần)", "시 (Si)", "祝 (zhù - chúc mừng)", "Bàn thờ thần linh để cầu mong may mắn."]
}
# --- 2. KHỞI TẠO BỘ NHỚ ---
if 'da_khoi_tao' not in st.session_state:
    danh_sach = list(radicals_data.items())
    random.shuffle(danh_sach)
    
    st.session_state.danh_sach_cau_hoi = danh_sach
    st.session_state.chi_so_hien_tai = 0
    st.session_state.diem_so = 0
    st.session_state.da_khoi_tao = True
    st.session_state.da_kiem_tra = False

# --- 3. GIAO DIỆN WEB ---
st.title("Chinh Phục Bộ Thủ 🏮")

# Lấy thông tin
index = st.session_state.chi_so_hien_tai
total = len(st.session_state.danh_sach_cau_hoi)

# Kiểm tra xem đã hết câu hỏi chưa
if index >= total:
    st.balloons()
    st.success(f"🎉 CHÚC MỪNG! BẠN ĐÃ HOÀN THÀNH.")
    st.header(f"Điểm số: {st.session_state.diem_so}/{total}")
    
    if st.button("Chơi lại từ đầu"):
        del st.session_state.da_khoi_tao
        st.rerun()
    st.stop()

# Lấy dữ liệu câu hỏi hiện tại
cau_hoi, thong_tin = st.session_state.danh_sach_cau_hoi[index]

# --- PHẦN SỬA LỖI QUAN TRỌNG ---
# Lấy từng món một thay vì lấy cả cục, để tránh lỗi thừa thiếu
nghia_dung = thong_tin[0]
am_han_han = thong_tin[1]
vi_du = thong_tin[2]

# Kiểm tra xem có món thứ 4 (Mẹo ghi nhớ) không? Nếu có thì lấy, không thì để trống
if len(thong_tin) > 3:
    meo_nho = thong_tin[3]
else:
    meo_nho = "" # Không có thì thôi

# Thanh tiến trình
st.progress((index / total))
st.write(f"Câu hỏi: {index + 1}/{total} | Điểm: {st.session_state.diem_so}")

# --- 4. HIỂN THỊ CÂU HỎI ---
st.markdown(f"""
    <h1 style='text-align: center; font-size: 100px; color: #ff4b4b;'>{cau_hoi}</h1>
""", unsafe_allow_html=True)

# --- 5. KHUNG TRẢ LỜI ---
if not st.session_state.da_kiem_tra:
    with st.form(key='my_form'):
        user_input = st.text_input("Ý nghĩa của bộ thủ này là gì?", placeholder="Ví dụ: Nhân, Người...")
        submit_button = st.form_submit_button(label='Kiểm tra')
        
        if submit_button:
            st.session_state.da_kiem_tra = True
            st.session_state.cau_tra_loi_nguoi_dung = user_input
            st.rerun()

else:
    # Xử lý kết quả
    dap_an_chinh = nghia_dung.split('(')[0].strip().lower()
    tra_loi = st.session_state.cau_tra_loi_nguoi_dung.strip().lower()
    
    if dap_an_chinh in tra_loi and tra_loi != "":
        st.success("✅ CHÍNH XÁC!")
        if 'cong_diem' not in st.session_state:
            st.session_state.diem_so += 1
            st.session_state.cong_diem = True
    else:
        st.error("❌ CHƯA ĐÚNG RỒI!")
    
    # Hiện thông tin (Đã thêm phần Mẹo nhớ)
    st.info(f"👉 **Nghĩa:** {nghia_dung}")
    st.write(f"🇰🇷 **Âm Hán Hàn:** {am_han_han}")
    st.write(f"📝 **Ví dụ:** {vi_du}")
    
    # Nếu có mẹo nhớ thì hiện thêm
    if meo_nho != "":
        st.warning(f"💡 **Mẹo nhớ:** {meo_nho}")
    
    if st.button("Câu tiếp theo ➡️"):
        st.session_state.chi_so_hien_tai += 1
        st.session_state.da_kiem_tra = False
        if 'cong_diem' in st.session_state: del st.session_state.cong_diem
        st.rerun()