import streamlit as st
from schedule_generator import generate_weekly_schedule

# =====================
# SUBJECTS BY CATEGORY
# =====================
subjects_tingkatan = [
    "Bahasa Melayu", "English", "Chinese", "Science", "Mathematics",
    "Sejarah", "Geografi", "Pendidikan Moral", "Pendidikan Seni Visual",
    "Asas Sains Komputer", "Pendidikan Jasmani dan Kesihatan"
]

subjects_sastera = [
    "Bahasa Melayu", "English", "Chinese", "Sejarah", "Geografi",
    "Account", "Pendidikan Seni Visual", "Pendidikan Moral",
    "Pendidikan Islam"
]

subjects_sains = [
    "Bahasa Melayu", "English", "Chinese", "Mathematics",
    "Additional Mathematics", "Physics", "Biologi", "Chemistry",
    "Asas Sains Komputer", "Sejarah", "Geografi", "Pendidikan Islam"
]

categories = {
    "📘 Tingkatan 1–3": subjects_tingkatan,
    "📙 Sastera": subjects_sastera,
    "📗 Sains": subjects_sains,
}

# Remove duplicates for global pool
all_subjects = sorted(list(set(subjects_tingkatan + subjects_sastera + subjects_sains)))

# =====================
# STREAMLIT APP
# =====================
st.set_page_config(page_title="📚 Penjana Jadual Ulang Kaji", layout="wide")

st.title("📅 Penjana Jadual Ulang Kaji")

st.markdown("Pilih kategori, kemudian pilih subjek. Anda juga boleh pilih semua subjek sekali gus.")

# --- Category selection ---
chosen_categories = st.multiselect(
    "📂 Pilih kategori murid:",
    options=list(categories.keys())
)

# --- Session state for subject selection ---
if "selected_subjects" not in st.session_state:
    st.session_state.selected_subjects = []

# Preselect subjects from chosen categories
preselected_subjects = []
for cat in chosen_categories:
    preselected_subjects.extend(categories[cat])

# Ensure no duplicates
preselected_subjects = list(set(preselected_subjects))

# Buttons to select/clear all
col1, col2 = st.columns([1,1])
with col1:
    if st.button("✅ Pilih Semua Subjek"):
        st.session_state.selected_subjects = all_subjects.copy()
with col2:
    if st.button("❌ Kosongkan Pilihan"):
        st.session_state.selected_subjects = []

# --- Subject selection ---
st.session_state.selected_subjects = st.multiselect(
    "📖 Pilih subjek:",
    options=all_subjects,
    default=st.session_state.selected_subjects or preselected_subjects
)

selected_subjects = st.session_state.selected_subjects

# --- Difficulty sliders ---
difficulties = {}
if selected_subjects:
    st.subheader("🎚 Tahap Kesukaran Subjek")
    for subj in selected_subjects:
        diff = st.slider(
            f"{subj}", min_value=1, max_value=5, value=3, step=1
        )
        difficulties[subj] = diff

# --- Inputs for schedule ---
st.subheader("⚙️ Tetapan Jadual")
daily_hours = st.number_input("Jumlah jam belajar sehari:", min_value=1.0, max_value=12.0, value=3.0, step=0.5)
subjects_per_day = st.number_input("Bilangan subjek maksimum sehari:", min_value=1, max_value=10, value=4)

# --- Generate button ---
if st.button("🚀 Jana Jadual"):
    if not selected_subjects:
        st.error("Sila pilih sekurang-kurangnya satu subjek.")
    else:
        plan = generate_weekly_schedule(selected_subjects, difficulties, daily_hours, subjects_per_day)
        st.success("✅ Jadual berjaya dijana!")

        # Display result
        for day, info in plan.items():
            st.markdown(f"### {day}")
            for subj, v in info.items():
                st.write(f"- {subj}: {v['minutes']} min ({v['hours']} jam)")
