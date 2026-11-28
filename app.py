import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="AgroPass",
    page_icon="🐄",
    layout="wide"
)

st.title("🐄 AgroPass")
st.caption("Цифровой паспорт крупного рогатого скота")

st.sidebar.title("Меню")
page = st.sidebar.radio(
    "Выберите раздел",
    ["Главная", "Животные", "Добавить животное"]
)

animals = [
    {"Номер": "AG001", "Кличка": "Белка", "Порода": "Голштинская", "Возраст": 3, "Статус": "Здорова"},
    {"Номер": "AG002", "Кличка": "Звёздочка", "Порода": "Айрширская", "Возраст": 4, "Статус": "Беременна"},
    {"Номер": "AG003", "Кличка": "Милка", "Порода": "Голштинская", "Возраст": 2, "Статус": "На лечении"},
]

if page == "Главная":
    st.header("Главная панель")

    col1, col2, col3 = st.columns(3)

    col1.metric("Всего животных", len(animals))
    col2.metric("Здоровы", 1)
    col3.metric("На лечении", 1)

    st.info("Добро пожаловать в систему AgroPass!")

elif page == "Животные":
    st.header("🐄 Список животных")

    df = pd.DataFrame(animals)
    st.dataframe(df, use_container_width=True)

    selected = st.selectbox(
        "Выберите животное",
        [animal["Кличка"] for animal in animals]
    )

    animal = next(a for a in animals if a["Кличка"] == selected)

    st.subheader("📋 Цифровой паспорт")
    st.write(f"**Инвентарный номер:** {animal['Номер']}")
    st.write(f"**Кличка:** {animal['Кличка']}")
    st.write(f"**Порода:** {animal['Порода']}")
    st.write(f"**Возраст:** {animal['Возраст']} года")
    st.write(f"**Статус здоровья:** {animal['Статус']}")

elif page == "Добавить животное":
    st.header("➕ Добавить животное")

    with st.form("animal_form"):
        number = st.text_input("Инвентарный номер")
        name = st.text_input("Кличка")
        breed = st.text_input("Порода")
        age = st.number_input("Возраст", min_value=0, max_value=30)

        submitted = st.form_submit_button("Добавить")

        if submitted:
            if number and name and breed:
                animals.append({
                    "Номер": number,
                    "Кличка": name,
                    "Порода": breed,
                    "Возраст": int(age),
                    "Статус": "Не указан"
                })
                st.success("Животное добавлено!")
            else:
                st.warning("Заполните все поля.")