import streamlit as st
import pandas as pd
import os
from fermatrica.model.model import Model, model_load_ext

st.set_page_config(
    page_title="FERMATRICA — Маркетинговый Анализ",
    layout="wide"
)

st.title("🌟 FERMATRICA UI — Маркетинговый Анализ без кода")

st.markdown("""
Загрузка данных CSV/Excel и построение модели FERMATRICA.
- Загрузи файл
- Построй модель
- Скачай результаты
""")

# --- Загрузка данных ---
uploaded_file = st.file_uploader("📂 Загрузите CSV/Excel файл", type=["csv","xlsx"])

model_path_input = st.text_input("Путь к сохранённой модели (опционально)")

if uploaded_file:
    if uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)
    else:
        df = pd.read_excel(uploaded_file)
    st.write("✅ Данные загружены", df.head())

    # --- Настройки модели ---
    target_col = st.selectbox("Выберите целевую колонку", df.columns)
    feature_cols = st.multiselect("Выберите признаки (features)", [c for c in df.columns if c != target_col])

    if st.button("🚀 Построить/Загрузить модель"):

        st.info("Модель загружается/строится...")

        # Если указан путь к существующей модели
        if model_path_input:
            model, dt_p, msg = model_load_ext(model_path_input)
            st.text(msg)
        else:
            # Создаём новый объект модели с dataset
            model = Model(path=None, ds=df)
            dt_p = df

        st.success("✅ Модель готова!")

        st.subheader("Пример данных для модели")
        st.write(dt_p.head())

        # --- Сохранение модели ---
        save_path = model.save(ds=dt_p)
        st.success(f"Модель сохранена в папку: {save_path}")

        # --- Экспорт отчёта ---
        try:
            from fermatrica_rep.fermatrica_rep.export import slides as fr_slides
            report_path = os.path.join(save_path, "report.pptx")
            fr_slides.export_report(model, report_path)
            st.success(f"Отчёт создан: {report_path}")
        except Exception as e:
            st.error(f"Ошибка при создании отчёта: {e}")