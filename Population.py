import pandas as pd
import plotly.express as px
import warnings
warnings.filterwarnings('ignore')

def load_and_prepare_data():
    url = "https://raw.githubusercontent.com/owid/co2-data/master/owid-co2-data.csv"
    data = pd.read_csv(url)
    
    df = data[["country", "year", "co2_per_capita", "population"]].dropna()
    
    non_countries = ["World", "Asia", "Europe", "Africa", "North America", 
                    "South America", "Oceania", "European Union", "Antarctica",
                    "Asia (excl. China and India)", "Europe (excl. EU-27)", 
                    "EU-27", "EU-28", "Europe (excl. EU-28)", "North America (excl. USA)",
                    "International transport", "Non-OECD (excl. China and India)",
                    "OECD (excl. USA)", "High-income countries", "Low-income countries",
                    "Lower-middle-income countries", "Upper-middle-income countries"]
    df = df[~df["country"].isin(non_countries)]
    df = df[df["year"] >= 1960]
    
    df['total_co2'] = df['co2_per_capita'] * df['population']
    
    return df

def add_continent_info(df):
    continent_map = {
        "China": "Asia", "India": "Asia", "Indonesia": "Asia", "Pakistan": "Asia",
        "Bangladesh": "Asia", "Japan": "Asia", "Philippines": "Asia", "Vietnam": "Asia",
        "Turkey": "Asia", "Iran": "Asia", "Thailand": "Asia", "Myanmar": "Asia",
        "South Korea": "Asia", "Iraq": "Asia", "Afghanistan": "Asia", "Saudi Arabia": "Asia",
        "Uzbekistan": "Asia", "Malaysia": "Asia", "Yemen": "Asia", "Nepal": "Asia",
        "North Korea": "Asia", "Sri Lanka": "Asia", "Kazakhstan": "Asia", "Syria": "Asia",
        "Cambodia": "Asia", "Jordan": "Asia", "Azerbaijan": "Asia", "United Arab Emirates": "Asia",
        "Tajikistan": "Asia", "Israel": "Asia", "Laos": "Asia", "Lebanon": "Asia",
        "Kyrgyzstan": "Asia", "Turkmenistan": "Asia", "Singapore": "Asia", "Oman": "Asia",
        "Palestine": "Asia", "Kuwait": "Asia", "Georgia": "Asia", "Mongolia": "Asia",
        "Armenia": "Asia", "Qatar": "Asia", "Bahrain": "Asia", "Timor-Leste": "Asia",
        "Cyprus": "Asia", "Bhutan": "Asia", "Maldives": "Asia", "Brunei": "Asia",
        "Nigeria": "Africa", "Ethiopia": "Africa", "Egypt": "Africa", "Democratic Republic of Congo": "Africa",
        "Tanzania": "Africa", "South Africa": "Africa", "Kenya": "Africa", "Uganda": "Africa",
        "Algeria": "Africa", "Sudan": "Africa", "Morocco": "Africa", "Angola": "Africa",
        "Mozambique": "Africa", "Ghana": "Africa", "Madagascar": "Africa", "Cameroon": "Africa",
        "Cote d'Ivoire": "Africa", "Niger": "Africa", "Burkina Faso": "Africa", "Mali": "Africa",
        "Malawi": "Africa", "Zambia": "Africa", "Senegal": "Africa", "Chad": "Africa",
        "Somalia": "Africa", "Zimbabwe": "Africa", "Guinea": "Africa", "Rwanda": "Africa",
        "Benin": "Africa", "Burundi": "Africa", "Tunisia": "Africa", "South Sudan": "Africa",
        "Togo": "Africa", "Sierra Leone": "Africa", "Libya": "Africa", "Congo": "Africa",
        "Liberia": "Africa", "Central African Republic": "Africa", "Mauritania": "Africa",
        "Eritrea": "Africa", "Namibia": "Africa", "Gambia": "Africa", "Botswana": "Africa",
        "Gabon": "Africa", "Lesotho": "Africa", "Guinea-Bissau": "Africa", "Equatorial Guinea": "Africa",
        "Mauritius": "Africa", "Eswatini": "Africa", "Djibouti": "Africa", "Comoros": "Africa",
        "Cabo Verde": "Africa", "Sao Tome and Principe": "Africa", "Seychelles": "Africa",
        "Russia": "Europe", "Germany": "Europe", "United Kingdom": "Europe", "France": "Europe",
        "Italy": "Europe", "Spain": "Europe", "Ukraine": "Europe", "Poland": "Europe",
        "Romania": "Europe", "Netherlands": "Europe", "Belgium": "Europe", "Czechia": "Europe",
        "Greece": "Europe", "Portugal": "Europe", "Sweden": "Europe", "Hungary": "Europe",
        "Belarus": "Europe", "Austria": "Europe", "Serbia": "Europe", "Switzerland": "Europe",
        "Bulgaria": "Europe", "Denmark": "Europe", "Finland": "Europe", "Slovakia": "Europe",
        "Norway": "Europe", "Ireland": "Europe", "Croatia": "Europe", "Moldova": "Europe",
        "Bosnia and Herzegovina": "Europe", "Albania": "Europe", "Lithuania": "Europe",
        "North Macedonia": "Europe", "Slovenia": "Europe", "Latvia": "Europe", "Estonia": "Europe",
        "Montenegro": "Europe", "Luxembourg": "Europe", "Malta": "Europe", "Iceland": "Europe",
        "Andorra": "Europe", "Monaco": "Europe", "Liechtenstein": "Europe", "San Marino": "Europe",
        "United States": "North America", "Mexico": "North America", "Canada": "North America",
        "Guatemala": "North America", "Haiti": "North America", "Cuba": "North America",
        "Dominican Republic": "North America", "Honduras": "North America", "Nicaragua": "North America",
        "El Salvador": "North America", "Costa Rica": "North America", "Panama": "North America",
        "Jamaica": "North America", "Puerto Rico": "North America", "Trinidad and Tobago": "North America",
        "Belize": "North America", "Bahamas": "North America", "Barbados": "North America",
        "Saint Lucia": "North America", "Grenada": "North America", "Saint Vincent and the Grenadines": "North America",
        "Antigua and Barbuda": "North America", "Dominica": "North America", "Saint Kitts and Nevis": "North America",
        "Brazil": "South America", "Colombia": "South America", "Argentina": "South America",
        "Peru": "South America", "Venezuela": "South America", "Chile": "South America",
        "Ecuador": "South America", "Bolivia": "South America", "Paraguay": "South America",
        "Uruguay": "South America", "Guyana": "South America", "Suriname": "South America",
        "Australia": "Oceania", "Papua New Guinea": "Oceania", "New Zealand": "Oceania",
        "Fiji": "Oceania", "Solomon Islands": "Oceania", "Vanuatu": "Oceania",
        "New Caledonia": "Oceania", "French Polynesia": "Oceania", "Samoa": "Oceania",
        "Guam": "Oceania", "Kiribati": "Oceania", "Micronesia (country)": "Oceania",
        "Tonga": "Oceania", "Marshall Islands": "Oceania", "Northern Mariana Islands": "Oceania",
        "American Samoa": "Oceania", "Palau": "Oceania", "Cook Islands": "Oceania",
        "Tuvalu": "Oceania", "Wallis and Futuna": "Oceania", "Nauru": "Oceania",
        "Niue": "Oceania", "Tokelau": "Oceania"
    }
    
    df["continent"] = df["country"].map(continent_map).fillna("Other")
    return df

def create_scatter_visualization(df):
    fig = px.scatter(
        df,
        x="population",
        y="co2_per_capita",
        animation_frame="year",
        animation_group="country",
        size="total_co2",
        color="continent",
        hover_name="country",
        log_x=True,
        size_max=60,
        title="Population Growth vs CO₂ Emissions (1960–Present)",
        labels={
            "population": "Population (log scale)",
            "co2_per_capita": "CO₂ emissions per capita (tons)",
            "total_co2": "Total CO₂ Emissions",
            "continent": "Continent"
        },
        category_orders={"continent": ["Asia", "Africa", "Europe", "North America", 
                                     "South America", "Oceania", "Other"]}
    )
    
    fig.update_layout(
        xaxis=dict(
            title="Population (log scale)",
            gridcolor='rgba(128, 128, 128, 0.2)'
        ),
        yaxis=dict(
            title="CO₂ emissions per capita (tons)",
            gridcolor='rgba(128, 128, 128, 0.2)'
        ),
        template="plotly_white",
        title_x=0.5,
        font=dict(size=12),
        showlegend=True,
        height=600
    )
    
    fig.layout.updatemenus[0].buttons[0].args[1]["frame"]["duration"] = 1000
    fig.layout.updatemenus[0].buttons[0].args[1]["transition"]["duration"] = 500
    
    return fig

def main():
    df = load_and_prepare_data()
    df = add_continent_info(df)
    fig = create_scatter_visualization(df)
    fig.show()
    
    save_html = input("Save as HTML? (y/n): ").lower().strip()
    if save_html in ['y', 'yes']:
        filename = "population_co2_scatter_plot.html"
        fig.write_html(filename)
        print(f"Saved as '{filename}'")

if __name__ == "__main__":
    main()