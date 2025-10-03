import matplotlib.pyplot as plt
from matplotlib.sankey import Sankey

# Mass Balance Sankey
def create_mass_balance_sankey():
    fig, ax = plt.subplots(figsize=(10, 5))
    sankey = Sankey(ax=ax, unit=None)
    sankey.add(flows=[100, -90, -10],
               labels=['Iron Ore', 'Pellets', 'Waste'],
               orientations=[0, 1, -1],
               facecolor='blue', alpha=0.6)
    sankey.finish()
    plt.title('Mass Balance - Pelletization Process')
    plt.savefig('mass_balance_sankey.png')
    plt.close()

# Energy Balance Sankey
def create_energy_balance_sankey():
    fig, ax = plt.subplots(figsize=(10, 5))
    sankey = Sankey(ax=ax, unit=None)
    sankey.add(flows=[500, -300, -150, -50],
               labels=['Energy Input', 'Useful Energy', 'Heat Loss', 'Other Losses'],
               orientations=[0, 1, -1, 0],
               facecolor='green', alpha=0.6)
    sankey.finish()
    plt.title('Energy Balance - Pelletization Process')
    plt.savefig('energy_balance_sankey.png')
    plt.close()

create_mass_balance_sankey()
create_energy_balance_sankey()
