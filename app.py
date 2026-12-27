import pandas as pd
import plotly.express as px
import streamlit as st

car_data = pd.read_csv('vehicles_us.csv')

def model_selector(
    car_data: pd.DataFrame,
    *,
    key: str,
    label: str = "Choose a model to display:",
) -> tuple[str | None, pd.DataFrame]:
    """Renderiza el selector de modelo y devuelve (modelo_elegido, df_filtrado)."""
    available_models = sorted(car_data["model"].dropna().unique())
    if not available_models:
        return None, car_data.iloc[0:0]

    selected_model = st.selectbox(
        label,
        options=available_models,
        key=key,
    )
    filtered_data = car_data[car_data["model"] == selected_model]
    return selected_model, filtered_data


def render_price_distribution(car_data: pd.DataFrame) -> None:
    with st.container(border=True):
        st.subheader("Price Distribution by Model")
        st.write(
            "Select a specific model to explore its price distribution. "
            "This visualization helps you understand how prices vary across different car models."
        )

        selected_model, filtered_data = model_selector(
            car_data,
            key="model_hist_selectbox",
        )

        if selected_model and not filtered_data.empty:
            fig = px.histogram(
                filtered_data,
                x="price",
                nbins=30,
                title=f"Price Distribution for {selected_model}",
            )
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("Select a car model to display the chart.")

        if st.checkbox("Show raw data", key="price_raw_data_checkbox"):
            st.dataframe(filtered_data, use_container_width=True)


def render_odometer_scatter(car_data: pd.DataFrame) -> None:
    with st.container(border=True):
        st.subheader("Price vs. Odometer by Model")
        st.write(
            "Select a specific model to inspect how odometer readings relate to asking price."
        )

        selected_model, filtered_data = model_selector(
            car_data,
            key="model_odometer_selectbox",
        )

        if selected_model and not filtered_data.empty:
            fig = px.scatter(
                filtered_data,
                x="odometer",
                y="price",
                opacity=0.65,
                title=f"Price vs. Odometer for {selected_model}",
                labels={"odometer": "Odometer", "price": "Price"},
            )
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("Select a car model to display the chart.")

        if st.checkbox("Show raw data", key="odometer_raw_data_checkbox"):
            st.dataframe(filtered_data, use_container_width=True)

st.title('Cartopia')

st.subheader('Explore the vehicle market with visual statistics')
st.write('Explore the vehicle market by comparing price distributions and odometer-versus-price relationships across models.')

render_price_distribution(car_data)
render_odometer_scatter(car_data)

st.divider()
st.markdown(
    "Made with ❤️ by JohanDev | [GitHub](https://github.com/joarenava)"
)