import streamlit as st
import matplotlib.pyplot as plt
from matplotlib.sankey import Sankey

# Function to create Mass Balance Sankey diagram
def create_mass_balance_sankey():
    fig, ax = plt.subplots(figsize=(8, 4))
    sankey = Sankey(ax=ax, unit=None)
    sankey.add(flows=[100, -90, -10],
               labels=['Iron Ore', 'Pellets', 'Waste'],
               orientations=[0, 1, -1],
               facecolor='blue', alpha=0.6)
    sankey.finish()
    plt.title('Mass Balance - Pelletization Process')
    return fig

# Function to create Energy Balance Sankey diagram
def create_energy_balance_sankey():
    fig, ax = plt.subplots(figsize=(8, 4))
    sankey = Sankey(ax=ax, unit=None)
    sankey.add(flows=[500, -300, -150, -50],
               labels=['Energy Input', 'Useful Energy', 'Heat Loss', 'Other Losses'],
               orientations=[0, 1, -1, 0],
               facecolor='green', alpha=0.6)
    sankey.finish()
    plt.title('Energy Balance - Pelletization Process')
    return fig

# Streamlit App
st.title("Pelletization Process - Sankey Diagrams")

st.header("Mass Balance")
mass_fig = create_mass_balance_sankey()
st.pyplot(mass_fig)

st.header("Energy Balance")
energy_fig = create_energy_balance_sankey()
st.pyplot(energy_fig)
