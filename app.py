import streamlit as st
import pandas as pd

# Cấu hình trang
st.set_page_config(page_title="Check ranking by HTKL")

st.title("Check ranking")
st.markdown("---")

# Đọc dữ liệu từ file CSV bạn đã tạo ở bước trước
try:
    # Lưu ý: sep=";" vì file của bạn dùng dấu chấm phẩy để ngăn cách
    df = pd.read_csv("bangdiemphantich.csv", sep=";")
    
    # Ô nhập tên
    name_query = st.text_input("🔍 Nhập tên bạn để tìm kiếm:", placeholder="Ví dụ: Anh Văn, Kiều Trang...")

    if name_query:
        # Lọc dữ liệu (không phân biệt hoa thường)
        result = df[df['Ho va Ten'].str.contains(name_query, case=False, na=False)]
        
        if not result.empty:
            st.success(f"Tìm thấy {len(result)} kết quả!")
            # Hiển thị bảng kết quả đẹp mắt
            column_config = {
                "Diem He 10": st.column_config.NumberColumn(format="%.2f"),
                "Diem He 4": st.column_config.NumberColumn(format="%.2f")
            }
            st.dataframe(
                result.style.highlight_max(axis=0, subset=['Diem He 10'], color='#2ecc71'),
                column_config=column_config
            )
        else:
            st.error("Không tìm thấy ai có tên này đâu nè! Thử lại nhé.")
    else:
        st.info("💡 Mẹo: Bạn chỉ cần nhập một phần tên (ví dụ: 'Linh') là máy sẽ tìm ra tất cả những người tên Linh.")
        
        # Hiển thị Top 5 người cao điểm nhất để "vinh danh"
        #st.subheader("🏆 Top 5 bảng vàng")
        #st.table(df.head(5))

except FileNotFoundError:
    st.warning("⚠️ Chưa tìm thấy file 'bangdiemphantich.csv'. Bạn hãy chạy file python lọc dữ liệu trước nhé!")