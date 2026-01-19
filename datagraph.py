import matplotlib.pyplot as plt 
import numpy as np 
import pandas as pd 
 
# Data uit je tabel 
data = { 
   "Categorie": [ 
       "voelt zich wel eens onveilig in eigen buurt", 
       "voelt zich vaak onveilig in eigen buurt", 
       "voelt zich wel eens onveilig", 
       "voelt zich vaak onveilig" 
   ], 
   "2023 (%)": [15.0, 2.2, 34.9, 2.1], 
   "2021 (%)": [13.9, 2.0, 33.0, 2.0] 
} 
df = pd.DataFrame(data) 
 
# Stijl instellen  
plt.style.use('default') 
fig, ax = plt.subplots(figsize=(14, 8)) 
 
# WITTE achtergrond 
fig.patch.set_facecolor('#F5A9B8') 
ax.set_facecolor('white') 
 
# Posities voor de staven 
x = np.arange(len(df["Categorie"])) 
width = 0.35 
 
# Roze/rode kleuren voor de staven (2023: roder, 2021: lichter roze) 
bar_2023 = ax.bar(x - width/2, df["2023 (%)"], width,  
                 label='2023',  
                 color='#FF3860',  # Helder roze/rood 
                 edgecolor='black',  # Zwarte rand voor contrast 
                 linewidth=1.5, 
                 alpha=0.9) 
 
bar_2021 = ax.bar(x + width/2, df["2021 (%)"], width,  
                 label='2021',  
                 color='#FF7EB3',  # Lichter roze 
                 edgecolor='black',  # Zwarte rand voor contrast 
                 linewidth=1.5, 
                 alpha=0.9) 
 
# Grafiek opmaak - ZWARTE tekst voor witte achtergrond 
ax.set_ylabel('Percentage (%)', fontsize=14, fontweight='bold', color='black') 
ax.set_title('Ontwikkeling van onveiligheidsgevoelens in Utrecht',  
            fontsize=18, fontweight='bold', color='black', pad=20) 
 
# X-as labels met zwarte tekst 
ax.set_xticks(x) 
ax.set_xticklabels(df["Categorie"], fontsize=12, color='black') 
plt.setp(ax.get_xticklabels(), rotation=15, ha='right') 
 
# Y-as opmaak 
ax.set_ylim(0, 40) 
ax.tick_params(axis='y', colors='black') 
ax.yaxis.grid(True, color='#888888', linestyle='--', linewidth=0.5)  # Lichtere gridlines 
 
# Randen zwart maken 
ax.spines['bottom'].set_color('black') 
ax.spines['left'].set_color('black') 
ax.spines['top'].set_visible(False) 
ax.spines['right'].set_visible(False) 
 
# Legenda met zwarte tekst 
legend = ax.legend(fontsize=12, frameon=True, framealpha=0.7,  
                  facecolor='white', edgecolor='black') 
for text in legend.get_texts(): 
   text.set_color('black') 
 
# Waarden boven de staven plaatsen 
def autolabel(bars): 
   for bar in bars: 
       height = bar.get_height() 
       ax.annotate(f'{height}%', 
                   xy=(bar.get_x() + bar.get_width() / 2, height), 
                   xytext=(0, 3),  # 3 punten verticale offset 
                   textcoords="offset points", 
                   ha='center', va='bottom', 
                   fontsize=10, fontweight='bold', color='black')  # Zwarte tekst 
 
autolabel(bar_2023) 
autolabel(bar_2021) 
 
# Layout aanpassen 
plt.tight_layout() 
plt.show() 
 

