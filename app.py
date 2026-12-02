
import streamlit as st

st.set_page_config(
    page_title="VOLNA ANALYTICS",
    page_icon="📊",
    layout="wide"
)

st.title("📊 VOLNA ANALYTICS")
st.subheader("Мониторинг филиалов сети «Волна»")
st.caption("2ГИС • Караганда • Казахстан")

st.divider()

st.info(
    "Добро пожаловать! Система мониторинга готовится к подключению 2ГИС."
)

st.header("Общая статистика")

col1, col2, col3 = st.columns(3)

col1.metric("Филиалов", "—")
col2.metric("Средний рейтинг", "—")
col3.metric("Всего отзывов", "—")

st.divider()

st.header("🏢 Мониторинг филиалов")

st.write(
    "Здесь появится список филиалов сети «Волна», "
    "их рейтинги и количество отзывов."
)

st.warning("Подключение API 2ГИС ещё не настроено.")

st.divider()

st.caption("VOLNA ANALYTICS | Версия 0.1")
