import streamlit as st
import pandas as pd
import os
import fermatrica as fm
import fermatrica_utils as fmu
import fermatrica_rep as fmr

st.set_page_config(
    page_title="FERMATRICA для маркетолога",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.title("🌟 FERMATRICA UI — маркетинговый анализ без кода")

st.markdown("""
Простой интерфейс для работы с **FERMATRICA**.  
1. Загружаете CSV/Excel с данными  
2. Нажимаете кнопку  
3. Получаете отчёт и графики  
""")

# --- Загрузка данных ---
uploaded_file = st.file_uploader(
    "📂 Загрузите CSV или Excel", 
    type=["csv","xlsx"]
)

if uploaded_file:
    if uploaded_file.name.endswith(".csv"):
        data = pd.read_csv(uploaded_file)
    else:
        data = pd.read_excel(uploaded_file)

    st.write("✅ Данные загружены", data.head())

    # --- Настройки модели ---
    st.sidebar.header("Настройки модели")
    target_col = st.sidebar.selectbox("Выберите колонку с результатом (target)", data.columns)
    feature_cols = st.sidebar.multiselect("Выберите признаки (features)", [c for c in data.columns if c != target_col])
    iterations = st.sidebar.slider("Количество итераций модели", 100, 1000, 200)

    if st.button("🚀 Построить модель"):
        try:
            st.info("Модель строится, подождите...")
            
            # Создаем объект модели (пример)
            model = fm.FermatricaModel()
            
            # Используем выбранные колонки
            model.fit(data[feature_cols + [target_col]])
            
            # Получаем отчет
            report = model.report()
            
            st.success("✅ Модель построена!")
            
            st.subheader("📊 Результаты")
            st.write(report.summary)
            
            # Простейший график (пример)
            st.line_chart(data[target_col])
        
        except Exception as e:
            st.error(f"Произошла ошибка: {e}")