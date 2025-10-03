import streamlit as st
import plotly.graph_objects as go

# Streamlit App Title
st.title("Pelletization Process - Sankey Diagram")

# Define nodes
nodes = [
    "Iron Ore Fines", "Bentonite", "Limestone", "Coke", "Water",  # Inputs
    "RM Input",  # Combined Raw Material Input
    "Hardened Pellets", "Sinter Lumps", "Dust/Fines", "Return Fines", "Slag", "Off-Gas Particulates"  # Outputs
]

# Define node indices
node_indices = {name: i for i, name in enumerate(nodes)}

# Define links (source, target, value)
links = [
    # Inputs to RM Input
    (node_indices["Iron Ore Fines"], node_indices["RM Input"], 1000),
    (node_indices["Bentonite"], node_indices["RM Input"], 20),
    (node_indices["Limestone"], node_indices["RM Input"], 80),
    (node_indices["Coke"], node_indices["RM Input"], 70),
    (node_indices["Water"], node_indices["RM Input"], 50),

    # RM Input to Outputs
    (node_indices["RM Input"], node_indices["Hardened Pellets"], 850),
    (node_indices["RM Input"], node_indices["Sinter Lumps"], 235),
    (node_indices["RM Input"], node_indices["Dust/Fines"], 20),
    (node_indices["RM Input"], node_indices["Return Fines"], 70),
    (node_indices["RM Input"], node_indices["Slag"], 30),
    (node_indices["RM Input"], node_indices["Off-Gas Particulates"], 15),
]

# Create Sankey diagram
fig = go.Figure(data=[go.Sankey(
    node=dict(
        pad=15,
        thickness=20,
        line=dict(color="black", width=0.5),
        label=nodes,
        color="rgba(31, 119, 180, 0.8)"
    ),
    link=dict(
        source=[link[0] for link in links],
        target=[link[1] for link in links],
        value=[link[2] for link in links],
        color="rgba(174, 199, 232, 0.6)"
    )
)])

fig.update_layout(title_text="Pelletization Process - Mass Balance Sankey", font_size=12)

# Display in Streamlit
st.plotly_chart(fig)
