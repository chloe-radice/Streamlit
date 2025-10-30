##APP STREAMLIT
import streamlit as st
import pandas as pd
import plotly.express as px
import os

data_path = os.path.join('..','data','CO2_per_capita.csv')

def load_data(filepath):

    co2_df = pd.read_csv(filepath, sep=";")
    co2_df_clean = co2_df.dropna(subset='CO2 Per Capita (metric tons)')
    filepath = os.path.join('..','data','geo_data.csv')
    df_cont = pd.read_csv(filepath, sep=',')
    df_cont_fin = df_cont[['Three_Letter_Country_Code','Continent_Name']]
    co2_df_fin = co2_df_clean.join(df_cont_fin.set_index('Three_Letter_Country_Code'), on= 'Country Code')
    
    return co2_df_fin

def top_n_emitters(df, year=2000, nb=10):
    
    df_res = df[df.Year == year].sort_values('CO2 Per Capita (metric tons)', ascending=False)
    df_res = df_res.head(nb)
    
    fig = px.bar(df_res, x='Country Name', y='CO2 Per Capita (metric tons)')
    
    return fig

def top_n_emitters_v2(df, start_year=2008, end_year=2011, nb=10):
    #years filter
    df_res = df[(df.Year >= start_year) & (df.Year <= end_year)]
    
    #do the mean for each country
    country_means = df_res.groupby(['Country Name','Continent_Name']).mean('CO2 Per Capita (metric tons)')
    
    #sort the values and keep nb_displayed
    country_means.reset_index(inplace= True)
    country_means = country_means.sort_values('CO2 Per Capita (metric tons)', ascending=False).head(nb)
    #create the fig
    fig = px.bar(country_means,x='Country Name', y='CO2 Per Capita (metric tons)', color='Continent_Name')
    #return the fig
    return fig

data = load_data(data_path)

st.title('Countries with highest CO2 emissions per Capita (metric tons)')

year_displayed = st.select_slider(label = 'Years',
                                  options= data.Year.sort_values(),
                                  value = (data.Year.min(),data.Year.max())
                                  )

nb_displayed = st.selectbox(label = 'Top ',
                            options = [3,5,10,20,30]
                            )
print(year_displayed)
print(year_displayed[0])
fig1 = top_n_emitters_v2(data, year_displayed[0],year_displayed[1], nb_displayed)
#fig2 = px.scatter_geo(data.sort_values('Year'),locations='Country Code', size='CO2 Per Capita (metric tons)', animation_frame='Year')
fig2 = px.choropleth(data.sort_values(by='Year'),
                     locations= 'Country Code',
                     color= 'CO2 Per Capita (metric tons)',
                     animation_frame='Year',
                     color_continuous_scale= px.colors.sequential.matter)
                     #["gold", "orangered","firebrick","maroon"])

st.plotly_chart(fig1)
st.plotly_chart(fig2)