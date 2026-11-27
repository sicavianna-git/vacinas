import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(
    page_title="Vacinação",
    layout="wide"
)

df = pd.read_csv('vacinacao2.csv')

st.title('VACINAS: Um dashboard sobre dados de vacinação no mundo')

fig1 = px.line(df, x = 'date', y = 'total_vaccinations', 
               color = 'location', 
               title = 'Dados de vacinação no mundo'
               )
fig1.update_layout(xaxis_title = 'Data',
                   yaxis_title = 'Total de vacinações',
                   title_font_size = 30)
fig1.show()

filtro = df.query('(location == "BRAZIL" or location == "UNITED STATES" or location == "INDIA")') 

fig2 = px.pie(filtro, values = 'people_fully_vaccinated', names = 'location',
              title = 'Pessoas totalmente vacinadas')
fig2.show()

filtro = df.query('location == "ASIA" or location == "CHINA"')

fig3 = px.histogram(filtro, x="daily_vaccinations", color="location", 
                    barmode="overlay", title = "Quantidade de vacinações diárias", 
                    )
fig3.update_layout(
    xaxis_title="Quantidade de vacinações diárias",
    yaxis_title="Número de registros",
    legend_title="Localidade"
)
fig3.show()

df["date"] = pd.to_datetime(df["date"])
paises = [
    "BRAZIL",
    "ARGENTINA",
    "CHILE",
    "URUGUAY",
    "UNITED STATES",
    "PORTUGAL",
    "SPAIN"
]
df_animacao = df[df["location"].isin(paises)].copy()
df_animacao["periodo"] = df_animacao["date"].dt.to_period("M")

df_animacao = (
    df_animacao
    .sort_values("date")
    .groupby(["location", "periodo"], as_index=False)
    .last()
)
df_animacao["mes"] = df_animacao["date"].dt.strftime("%Y-%m")
df_animacao = df_animacao.drop(columns="periodo")
fig4 = px.scatter(
    df_animacao,
    x="people_vaccinated_per_hundred",
    y="people_fully_vaccinated_per_hundred",
    animation_frame="mes",
    animation_group="location",
    size="total_vaccinations",
    color="location",
    hover_name="location",
    hover_data={
        "mes": True,
        "people_vaccinated_per_hundred": ":.2f",
        "people_fully_vaccinated_per_hundred": ":.2f",
        "total_vaccinations": ":,.0f",
        "date": False
    },
    size_max=55,
    range_x=[0, 100],
    range_y=[0, 100],
    labels={
        "people_vaccinated_per_hundred":
            "Pessoas vacinadas por 100 habitantes",
        "people_fully_vaccinated_per_hundred":
            "Pessoas completamente vacinadas por 100 habitantes",
        "total_vaccinations": "Total de doses aplicadas",
        "location": "País",
        "mes": "Período"
    },
    title="Evolução da vacinação contra a Covid-19"
)

fig.update_layout(
    title={
        "text": "Distribuição das vacinações diárias na Ásia e na China",
        "x": 0.5,
        "xanchor": "center"
    },
    xaxis_title="Quantidade de vacinações diárias",
    yaxis_title="Número de registros",
    legend_title_text="Localidade",
    template="plotly_white",
    height=550
)

fig4.show()



st.plotly_chart(fig1, use_container_width=True)
st.plotly_chart(fig2, use_container_width=True)
st.plotly_chart(fig3, use_container_width=True)
st.plotly_chart(fig4, use_container_width=True)
