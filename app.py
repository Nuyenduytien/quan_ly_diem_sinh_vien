
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
data = {
    "Ho_ten": ["An", "Binh", "Chi", "Dung", "Ha",
               "Lan", "Minh", "Nam", "Phuc", "Trang"],
    "Chuyen_can": [9, 8, 7, 10, 8, 7, 9, 8, 9, 10],
    "Giua_ky": [8, 9, 7, 8, 8, 6, 9, 7, 8, 9],
    "Cuoi_ky": [8, 9, 8, 9, 7, 8, 9, 8, 8, 10]
}

df = pd.DataFrame(data)
df["Tong_ket"] = (
    0.2 * df["Chuyen_can"]
    + 0.3 * df["Giua_ky"]
    + 0.5 * df["Cuoi_ky"]
).round(1)
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7:
        return "Khá"
    elif diem >= 5:
        return "Trung bình"
    else:
        return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)
st.set_page_config(page_title="Quản lý điểm sinh viên",
                   page_icon="📚",
                   layout="wide")

st.title("📚 QUẢN LÝ ĐIỂM SINH VIÊN")
st.write("Ứng dụng quản lý và thống kê kết quả học tập của sinh viên.")
st.subheader("1. Bảng điểm sinh viên")

st.dataframe(
    df.rename(columns={
        "Ho_ten": "Họ tên",
        "Chuyen_can": "Chuyên cần",
        "Giua_ky": "Giữa kỳ",
        "Cuoi_ky": "Cuối kỳ",
        "Tong_ket": "Tổng kết",
        "Xep_loai": "Xếp loại"
    }),
    use_container_width=True,
    hide_index=True
)

st.subheader("2. Thống kê kết quả học tập")

diem_tb = df["Tong_ket"].mean()
sv_cao = df.loc[df["Tong_ket"].idxmax()]
sv_thap = df.loc[df["Tong_ket"].idxmin()]
so_sv_dat = (df["Tong_ket"] >= 5).sum()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Điểm trung bình", f"{diem_tb:.2f}")
col2.metric("Điểm cao nhất", f"{sv_cao['Tong_ket']:.1f}")
col3.metric("Điểm thấp nhất", f"{sv_thap['Tong_ket']:.1f}")
col4.metric("Số sinh viên đạt", f"{so_sv_dat}/10")

st.write(f"🏆 Sinh viên cao nhất: **{sv_cao['Ho_ten']}**")
st.write(f"📌 Sinh viên thấp nhất: **{sv_thap['Ho_ten']}**")
st.subheader("3. Tra cứu thông tin sinh viên")

ten_sv = st.selectbox("Chọn sinh viên:", df["Ho_ten"])

sv = df[df["Ho_ten"] == ten_sv].iloc[0]

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric("Chuyên cần", sv["Chuyen_can"])
col2.metric("Giữa kỳ", sv["Giua_ky"])
col3.metric("Cuối kỳ", sv["Cuoi_ky"])
col4.metric("Tổng kết", f"{sv['Tong_ket']:.1f}")
col5.metric("Xếp loại", sv["Xep_loai"])
st.subheader("4. Biểu đồ điểm tổng kết")

fig, ax = plt.subplots(figsize=(10, 5))

ax.barh(df["Ho_ten"], df["Tong_ket"],
        color="cornflowerblue")

ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Họ tên sinh viên")
ax.set_title("ĐIỂM TỔNG KẾT CỦA 10 SINH VIÊN")
ax.set_xlim(0, 10)
ax.grid(axis="x", linestyle="--", alpha=0.5)

st.pyplot(fig)
st.markdown("---")
st.caption("Người tạo ứng dụng: [Nguyễn Duy Tiến] - MSSV: [0512080138051")

