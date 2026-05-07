import dash
from dash import dcc, html, Input, Output, State
import dash_bootstrap_components as dbc
import plotly.express as px
import plotly.graph_objects as go
from model_engine import AINutritionEngine

# PRO VISUAL CONFIG
UI = {
    "glass": {"backdropFilter": "blur(30px)", "backgroundColor": "rgba(0,0,0,0.85)", "border": "1px solid rgba(255,255,255,0.15)"},
    "accent": "#00FFCC", "gold": "#FFD700", "white": "#FFFFFF"
}

app = dash.Dash(__name__, external_stylesheets=[dbc.themes.BOOTSTRAP, dbc.icons.BOOTSTRAP], suppress_callback_exceptions=True)
engine = AINutritionEngine()
metrics, winner = engine.perform_model_tournament()

app.layout = html.Div([
    dcc.Location(id='url', refresh=False),
    html.Div(id='page-content')
], style={
    "backgroundImage": "url('/assets/image_ee28d0.jpg')", 
    "backgroundSize": "cover", "backgroundAttachment": "fixed", "minHeight": "100vh"
})

def landing_page():
    return html.Div([
        dbc.Container([
            html.Div([
                html.H1("AI NUTRITION HEALTH COMMANDS", className="display-3 fw-bold text-center mb-4", 
                        style={"color": UI['gold'], "textShadow": "0 0 25px #FFD700"}),
                html.P("PREDICTIVE MEDICAL INTELLIGENCE & DIETARY OPTIMIZATION", className="text-center text-white-50 lead mb-5"),
                html.Div([
                    dbc.Button([html.I(className="bi bi-activity me-3"), "ENTER COMMAND CENTRE"], 
                               id="start-btn", href="/dashboard", size="lg",
                               style={"background": "linear-gradient(45deg, #FFD700, #FFA500)", "border": "none", 
                                      "padding": "25px 80px", "borderRadius": "60px", "color": "black", "fontWeight": "900"})
                ], className="d-flex justify-content-center")
            ], style=UI['glass'], className="p-5 rounded-5 shadow-lg border-gold")
        ], style={"paddingTop": "15vh"})
    ])

def dashboard():
    return dbc.Container([
        html.H2("🛰️ AI NUTRITION HEALTH COMMANDS", className="text-center py-5 fw-bold", style={"color": UI['gold'], "letterSpacing": "2px"}),
        
        # AI MONITORING HUB
        dbc.Row([
            dbc.Col([
                dbc.Card([
                    dbc.CardHeader(html.H5("AI MODEL TOURNAMENT", className="fw-bold")),
                    dbc.CardBody([
                        html.Div([html.Small("CHAMPION ARCHITECTURE"), html.H4(winner.upper(), style={"color": UI['accent']})], className="text-center mb-4 border p-2 rounded"),
                        html.P(f"Clustering Score: {metrics['Clustering Score']}"),
                        dbc.Progress(value=metrics['Clustering Score']*100, color="info", className="mb-3", striped=True),
                        html.P(f"Classification Accuracy: {metrics['Classification Accuracy']}"),
                        dbc.Progress(value=metrics['Classification Accuracy']*100, color="success", className="mb-3", striped=True),
                        html.P(f"Regression R2: {metrics['Regression Score']}"),
                        dbc.Progress(value=metrics['Regression Score']*100, color="danger", striped=True),
                    ])
                ], style=UI['glass'], className="text-white h-100")
            ], width=4),
            dbc.Col([
                dbc.Card([
                    dcc.Graph(figure=px.scatter_3d(engine.df, x='Calories', y='Protein (g)', z='Total Fat (g)', color='Food_type', template="plotly_dark")
                             .update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', margin=dict(l=0,r=0,b=0,t=0)))
                ], style=UI['glass'], className="border-0 h-100")
            ], width=8)
        ], className="g-4 mb-5"),

        # COMMAND CONSOLE (Input Grid)
        dbc.Row([
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        html.H5("🛠️ SYSTEM COMMAND CONSOLE", className="text-center mb-4", style={"color": UI['gold']}),
                        dbc.Row([
                            dbc.Col([html.Label("Weight (kg)"), dbc.Input(id='w-in', type="number", value=75, className="bg-dark text-white")], width=2),
                            dbc.Col([html.Label("Height (cm)"), dbc.Input(id='h-in', type="number", value=175, className="bg-dark text-white")], width=2),
                            dbc.Col([html.Label("Sugar Level"), dbc.Input(id='s-in', type="number", value=110, className="bg-dark text-white")], width=2),
                            dbc.Col([html.Label("BP"), dbc.Input(id='b-in', type="number", value=120, className="bg-dark text-white")], width=3),
                            dbc.Col([html.Label("Cholesterol"), dbc.Input(id='c-in', type="number", value=190, className="bg-dark text-white")], width=3),
                        ], className="mb-4"),
                        dbc.Row([
                            dbc.Col([html.Label("Food Preference"), dcc.Dropdown(id='p-in', options=['Veg', 'Non-Veg', 'Vegan', 'Random'], value='Random', className="text-dark")], width=3),
                            dbc.Col([html.Label("Country"), dcc.Dropdown(id='co-in', options=sorted(engine.df['country'].unique()), value='England', className="text-dark")], width=3),
                            dbc.Col([html.Label("City"), dcc.Dropdown(id='ct-in', className="text-dark")], width=3),
                            dbc.Col([html.Label("AI Cluster Logic"), dcc.Dropdown(id='m-in', options=['Diverse Variety', 'Strict Efficiency'], value='Diverse Variety', className="text-dark")], width=3),
                        ], className="mb-4"),
                        dbc.Button("GENERATE BIOMETRIC DIET PLAN", id="gen-btn", n_clicks=0, 
                                   style={"background": UI['accent'], "color": "black", "fontWeight": "900", "width": "100%", "padding": "15px"})
                    ])
                ], style=UI['glass'], className="text-white border-gold shadow-lg")
            ], width=12)
        ], className="mb-5"),

        dcc.Loading(id="loading", children=[html.Div(id='plan-output')], type="circle", color=UI['accent'])
    ], fluid=True)

# --- CALLBACK ROUTING ---
@app.callback(Output('page-content', 'children'), Input('url', 'pathname'))
def router(path):
    return dashboard() if path == '/dashboard' else landing_page()

@app.callback(Output('ct-in', 'options'), Input('co-in', 'value'))
def set_cities(country_val):
    if not country_val: return []
    cities = engine.df[engine.df['country'] == country_val]['city'].unique()
    return [{'label': i, 'value': i} for i in sorted(cities)]

@app.callback(
    Output('plan-output', 'children'),
    Input('gen-btn', 'n_clicks'),
    [State('w-in','value'), State('h-in','value'), State('co-in','value'), State('ct-in','value'), 
     State('s-in','value'), State('b-in','value'), State('c-in','value'), State('p-in','value'), State('m-in','value')]
)
def generate(n, w, h, co, ct, s, b, ch, p, mode):
    if n == 0 or not ct:
        return html.Div("COMMAND CENTRE READY: INPUT DATA AND ACTIVATE", className="text-center text-white-50 p-5", style=UI['glass'])
    
    meals, bmi, targets = engine.get_clinical_plan(w, h, co, ct, s, b, ch, p, mode)
    
    # BIO-MONITOR BAR (Solid Visibility)
    monitor = dbc.Row([
        dbc.Col(dbc.Card([html.H2(f"{w} kg"), "INPUT WEIGHT"], color="primary", className="text-center p-3 text-white")),
        dbc.Col(dbc.Card([html.H2(f"{h} cm"), "INPUT HEIGHT"], color="info", className="text-center p-3 text-white")),
        dbc.Col(dbc.Card([html.H2(bmi), "CALCULATED BMI"], color="success", className="text-center p-3 text-white")),
    ], className="mb-5 g-4")

    # DIET CARDS
    cards = dbc.Row([
        dbc.Col(dbc.Card([
            dbc.CardImg(src=app.get_asset_url(m['img']), top=True, style={"height": "200px", "objectFit": "cover"}),
            dbc.CardBody([
                html.Small(m['time'], className="text-warning fw-bold"),
                html.H6(m['item'], className="fw-bold text-truncate text-white"),
                html.P(f"📍 {m['restaurant']}", className="small text-white-50 mb-0"),
                dbc.Badge(f"{m['kcal']} kcal", color="danger", className="mt-2")
            ])
        ], style=UI['glass'], className="border-0 shadow h-100")) for m in meals
    ], className="g-4 mb-5")

    # TARGET GOAL GRAPH
    fig = go.Figure(data=[
        go.Bar(name='Current Status', x=['Weight', 'Sugar', 'BP', 'Cholesterol'], y=[targets['w'][0], targets['s'][0], targets['b'][0], targets['c'][0]], marker_color="#FF4D4D"),
        go.Bar(name='Ideal Target', x=['Weight', 'Sugar', 'BP', 'Cholesterol'], y=[targets['w'][1], targets['s'][1], targets['b'][1], targets['c'][1]], marker_color=UI['accent'])
    ]).update_layout(barmode='group', template="plotly_dark", paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')

    return [monitor, cards, dbc.Card(dcc.Graph(figure=fig), style=UI['glass'], className="p-4 shadow-lg")]

if __name__ == '__main__':
    app.run(debug=True, port=8050)