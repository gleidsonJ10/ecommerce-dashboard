import pandas as pd
import plotly.express as px
from dash import Dash, html, dcc, Input, Output

# =========================
# 1. Ler dados
# =========================
df = pd.read_csv('ecommerce_estatistica.csv')

print("COLUNAS DO DATASET:", df.columns)

# =========================
# 2. Definir colunas
# =========================
colunas_numericas = df.select_dtypes(include='number').columns

# 🔥 Definido automaticamente no seu caso
coluna_filtro = 'Gênero'

print("COLUNA USADA NO FILTRO:", coluna_filtro)

# =========================
# 3. Criar app
# =========================
app = Dash(__name__, external_stylesheets=[
    "https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600&display=swap"
])

# =========================
# 4. Layout
# =========================
app.layout = html.Div(style={
    'display': 'flex',
    'fontFamily': 'Poppins, sans-serif',
    'backgroundColor': '#0F0F1B'
}, children=[

    # 🔹 SIDEBAR
    html.Div(style={
        'width': '20%',
        'background': 'linear-gradient(180deg, #1E1E2F, #151522)',
        'padding': '20px',
        'color': 'white'
    }, children=[

        html.H2("📊 Dashboard"),

        html.Label("Filtrar por Gênero:", style={'marginTop': '20px'}),

        dcc.Dropdown(
            id='filtro',
            options=[{'label': i, 'value': i} for i in df[coluna_filtro].dropna().unique()],
            multi=True,
            placeholder="Selecione..."
        ),

    ]),

    # 🔹 CONTEÚDO
    html.Div(style={'width': '80%', 'padding': '20px', 'color': 'white'}, children=[

        html.H1("E-commerce Analytics", style={'textAlign': 'center'}),

        # KPIs PROFISSIONAIS
        html.Div(style={'display': 'flex', 'gap': '20px', 'marginBottom': '20px'}, children=[

            html.Div(id='kpi_total', style={
                'background': '#27293D',
                'padding': '20px',
                'borderRadius': '12px',
                'flex': 1,
                'textAlign': 'center'
            }),

            html.Div(id='kpi_media', style={
                'background': '#27293D',
                'padding': '20px',
                'borderRadius': '12px',
                'flex': 1,
                'textAlign': 'center'
            }),

            html.Div(id='kpi_max', style={
                'background': '#27293D',
                'padding': '20px',
                'borderRadius': '12px',
                'flex': 1,
                'textAlign': 'center'
            }),

        ]),

        dcc.Graph(id='hist'),
        dcc.Graph(id='scatter'),
        dcc.Graph(id='bar'),
        dcc.Graph(id='grafico_preco'),

    ])

])

# =========================
# 5. Callback
# =========================
@app.callback(
    Output('hist', 'figure'),
    Output('scatter', 'figure'),
    Output('bar', 'figure'),
    Output('grafico_preco', 'figure'),
    Output('kpi_total', 'children'),
    Output('kpi_media', 'children'),
    Output('kpi_max', 'children'),
    Input('filtro', 'value')
)
def atualizar(filtro):

    df_filtrado = df.copy()

    # 🔥 FILTRO REAL
    if filtro:
        df_filtrado = df_filtrado[df_filtrado[coluna_filtro].isin(filtro)]

    col = colunas_numericas[0]

    total = df_filtrado[col].sum()
    media = df_filtrado[col].mean()
    maximo = df_filtrado[col].max()

    # 📊 Histograma
    fig_hist = px.histogram(df_filtrado, x=col, template='plotly_dark')

    # 📊 Scatter
    fig_scatter = px.scatter(
        df_filtrado,
        x=colunas_numericas[0],
        y=colunas_numericas[1] if len(colunas_numericas) > 1 else colunas_numericas[0],
        template='plotly_dark'
    )

    # 📊 Barras melhorado
    top = df_filtrado[coluna_filtro].value_counts().head(10)

    fig_bar = px.bar(
        x=top.index,
        y=top.values,
        template='plotly_dark',
        labels={'x': coluna_filtro, 'y': 'Quantidade'}
    )

    fig_bar.update_layout(
        title=f"Top 10 por {coluna_filtro}",
        xaxis_tickangle=-30,
        margin=dict(l=40, r=40, t=60, b=120)
    )

    # 📊 Boxplot (DIFERENCIAL)
    fig_preco = px.box(
        df_filtrado,
        x=coluna_filtro,
        y='Preço',
        template='plotly_dark'
    )

    # 💎 KPIs PROFISSIONAIS
    kpi_total = html.Div([
        html.H4("Total"),
        html.H2(f"{total:,.0f}")
    ])

    kpi_media = html.Div([
        html.H4("Média"),
        html.H2(f"{media:,.2f}")
    ])

    kpi_max = html.Div([
        html.H4("Máximo"),
        html.H2(f"{maximo:,.0f}")
    ])

    return (
        fig_hist,
        fig_scatter,
        fig_bar,
        fig_preco,
        kpi_total,
        kpi_media,
        kpi_max
    )

# =========================
# 6. Rodar
# =========================
if __name__ == '__main__':
    app.run(debug=True)