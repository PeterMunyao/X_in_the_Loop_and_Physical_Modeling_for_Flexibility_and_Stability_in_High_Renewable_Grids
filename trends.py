import matplotlib.pyplot as plt
import matplotlib

# Set Garamond as the default font family
matplotlib.rcParams['font.family'] = 'Garamond'
matplotlib.rcParams['font.size'] = 16
matplotlib.rcParams['pdf.fonttype'] = 42   # embed TrueType fonts in PDF (editable/selectable text)
matplotlib.rcParams['ps.fonttype'] = 42

# Data
environments = [
    "MATLAB / Simulink",
    "RT-LAB",
    "TyphoonTest / Typhoon software",
    "RSCAD",
    "StarSim HIL",
    "PLECS",
    "PSCAD / EMTDC",
    "Python",
    "dSPACE ControlDesk / RTI / RTW",
    "LabVIEW",
    "DIgSILENT PowerFactory",
    "OpenDSS",
    "PSIM",
    "OpenFAST",
]

percentages = [43.9, 19.7, 13.2, 6.6, 4.4, 4.4, 3.9, 3.1, 3.1, 1.3, 1.8, 0.9, 0.4, 0.4]

# Reverse so the largest bar appears at the top
environments = environments[::-1]
percentages = percentages[::-1]

# Create the figure
fig, ax = plt.subplots(figsize=(10, 8))

# Slim horizontal bars
bars = ax.barh(environments, percentages, height=0.4, color='steelblue', edgecolor='black', linewidth=0.8)

# Add value labels at the end of each bar
for bar, value in zip(bars, percentages):
    ax.text(
        bar.get_width() + 0.5,
        bar.get_y() + bar.get_height() / 2,
        f"{value}%",
        va='center',
        ha='left',
        fontsize=16,
        fontfamily='Garamond'
    )

# Axis labels and title
ax.set_xlabel("Percentage share of papers (%)", fontsize=18, fontfamily='Garamond')
ax.set_ylabel("Software environments", fontsize=18, fontfamily='Garamond')
ax.set_title("Software Environments Used in Studies", fontsize=20, fontfamily='Garamond')

# Tick label formatting
ax.tick_params(axis='both', labelsize=16)
for label in ax.get_xticklabels() + ax.get_yticklabels():
    label.set_fontfamily('Garamond')
    label.set_fontsize(16)

# X-axis range for the slim bars
ax.set_xlim(0, max(percentages) + 6)

# Light grid for readability
ax.grid(axis='x', linestyle='--', alpha=0.5)
ax.set_axisbelow(True)

# Remove top and right spines for a cleaner look
for spine in ['top', 'right']:
    ax.spines[spine].set_visible(False)

plt.tight_layout()

# Save as PDF (vector output, fonts embedded)
plt.savefig("software_environments_bar.pdf", format='pdf', bbox_inches='tight')
plt.show()



#------------------


import matplotlib.pyplot as plt
import matplotlib

# Set Garamond as the default font family
matplotlib.rcParams['font.family'] = 'Garamond'
matplotlib.rcParams['font.size'] = 16
matplotlib.rcParams['pdf.fonttype'] = 42   # embed TrueType fonts in PDF (editable/selectable text)
matplotlib.rcParams['ps.fonttype'] = 42

# Data
environments = [
    "MATLAB / Simulink",
    "RT-LAB",
    "TyphoonTest / Typhoon software",
    "RSCAD",
    "StarSim HIL",
    "PLECS",
    "PSCAD / EMTDC",
    "Python",
    "dSPACE ControlDesk / RTI / RTW",
    "LabVIEW",
    "DIgSILENT PowerFactory",
    "OpenDSS",
    "PSIM",
    "OpenFAST",
]

percentages = [43.9, 19.7, 13.2, 6.6, 4.4, 4.4, 3.9, 3.1, 3.1, 1.3, 1.8, 0.9, 0.4, 0.4]

# Reverse so the largest bar appears at the top
environments = environments[::-1]
percentages = percentages[::-1]

# Create the figure
fig, ax = plt.subplots(figsize=(10, 7))

# Slim horizontal bars
bars = ax.barh(environments, percentages, height=0.4, color='steelblue', edgecolor='black', linewidth=0.8)

# Add value labels at the end of each bar
for bar, value in zip(bars, percentages):
    ax.text(
        bar.get_width() + 0.5,
        bar.get_y() + bar.get_height() / 2,
        f"{value}%",
        va='center',
        ha='left',
        fontsize=20,
        fontfamily='Garamond'
    )

# Axis labels (bold, size 18)
ax.set_xlabel("Percentage share of papers (%)", fontsize=22, fontweight='bold', fontfamily='Garamond')
ax.set_ylabel("Software environments", fontsize=22, fontweight='bold', fontfamily='Garamond')

# Tick label formatting
ax.tick_params(axis='both', labelsize=20)
for label in ax.get_xticklabels() + ax.get_yticklabels():
    label.set_fontfamily('Garamond')
    label.set_fontsize(20)

# X-axis range: extended to 100%
ax.set_xlim(0, 100)
ax.set_xticks(range(0, 101, 10))   # ticks every 10%

# Light grid for readability
ax.grid(axis='x', linestyle='--', alpha=0.5)
ax.set_axisbelow(True)

# Remove top and right spines for a cleaner look
for spine in ['top', 'right']:
    ax.spines[spine].set_visible(False)

plt.tight_layout()

# Save as PDF (vector output, fonts embedded)
plt.savefig("software_environments_bar.pdf", format='pdf', bbox_inches='tight')
plt.show()

#-------------------------------


import matplotlib.pyplot as plt
import matplotlib

# Set Garamond as the default font family
matplotlib.rcParams['font.family'] = 'Garamond'
matplotlib.rcParams['font.size'] = 16
matplotlib.rcParams['pdf.fonttype'] = 42   # embed TrueType fonts in PDF (editable/selectable text)
matplotlib.rcParams['ps.fonttype'] = 42

# Data
platforms = [
    "OPAL-RT",
    "RTDS",
    "Typhoon HIL",
    "dSPACE",
    "StarSim",
    "NI PXI / PXIe",
    "PLECS RT Box",
    "Speedgoat",
    "Imperix",
]

percentages = [31.5, 14.3, 12.6, 11.3, 4.6, 3.4, 3.4, 2.9, 1.7]

# Reverse so the largest bar appears at the top
platforms = platforms[::-1]
percentages = percentages[::-1]

# Create the figure
fig, ax = plt.subplots(figsize=(10, 7))

# Slim horizontal bars
bars = ax.barh(platforms, percentages, height=0.4, color='steelblue', edgecolor='black', linewidth=0.8)

# Add value labels at the end of each bar
for bar, value in zip(bars, percentages):
    ax.text(
        bar.get_width() + 0.25,
        bar.get_y() + bar.get_height() / 2,
        f"{value}%",
        va='center',
        ha='left',
        fontsize=20,
        fontfamily='Garamond'
    )

# Axis labels (bold, size 22)
ax.set_xlabel("Percentage share of papers (%)", fontsize=22, fontweight='bold', fontfamily='Garamond')
ax.set_ylabel("Real-time simulation platform / hardware", fontsize=22, fontweight='bold', fontfamily='Garamond')

# Tick label formatting
ax.tick_params(axis='both', labelsize=20)
for label in ax.get_xticklabels() + ax.get_yticklabels():
    label.set_fontfamily('Garamond')
    label.set_fontsize(20)

# X-axis range: extended to 40% (data max is 31.5%, so 40% gives comfortable headroom)
ax.set_xlim(0, 40)
ax.set_xticks(range(0, 101, 5))   # ticks every 5%

# Light grid for readability
ax.grid(axis='x', linestyle='--', alpha=0.5)
ax.set_axisbelow(True)

# Remove top and right spines for a cleaner look
for spine in ['top', 'right']:
    ax.spines[spine].set_visible(False)

plt.tight_layout()

# Save as PDF (vector output, fonts embedded)
plt.savefig("platform_frequency_bar.pdf", format='pdf', bbox_inches='tight')
plt.show()


#-------------------------------

import matplotlib.pyplot as plt
import matplotlib
import numpy as np

# Set Garamond as the default font family
matplotlib.rcParams['font.family'] = 'Garamond'
matplotlib.rcParams['font.size'] = 16
matplotlib.rcParams['pdf.fonttype'] = 42   # embed TrueType fonts in PDF (editable/selectable text)
matplotlib.rcParams['ps.fonttype'] = 42

# Data
platforms = [
    "OPAL-RT",
    "RTDS",
    "Typhoon HIL",
    "dSPACE",
    "ModelingTech MT-series",
    "StarSim",
    "NI PXI / PXIe",
    "PLECS RT Box",
    "Speedgoat",
    "Imperix",
]

# Counts per year (2024, 2025, 2026)
counts_2024 = [13, 6, 7, 6, 1, 1, 3, 2, 0, 1]
counts_2025 = [30, 17, 17, 16, 3, 6, 1, 3, 5, 0]
counts_2026 = [31, 11, 6, 5, 10, 4, 4, 3, 2, 3]

# Reverse so the largest total appears at the top
platforms = platforms[::-1]
counts_2024 = counts_2024[::-1]
counts_2025 = counts_2025[::-1]
counts_2026 = counts_2026[::-1]

# Create the figure
fig, ax = plt.subplots(figsize=(10, 10))

# Spacing controls
group_gap = 1.0      # distance between platform groups
bar_height = 0.22    # thickness of each individual bar
inner_gap = 0.0      # gap between bars inside a group (0 = bars touch)

# Center positions of each platform group
y = np.arange(len(platforms)) * group_gap

# Offsets for the three year-bars within each group
offset = bar_height + inner_gap
y_2024 = y + offset
y_2025 = y
y_2026 = y - offset

# Three slim grouped bars per platform
bars_24 = ax.barh(y_2024, counts_2024, height=bar_height,
                  color='lightsteelblue', edgecolor='black', linewidth=0.8, label='2024')
bars_25 = ax.barh(y_2025, counts_2025, height=bar_height,
                  color='steelblue',      edgecolor='black', linewidth=0.8, label='2025')
bars_26 = ax.barh(y_2026, counts_2026, height=bar_height,
                  color='midnightblue',  edgecolor='black', linewidth=0.8, label='2026')

# Add value labels at the end of each bar
for bars, counts in [(bars_24, counts_2024), (bars_25, counts_2025), (bars_26, counts_2026)]:
    for bar, value in zip(bars, counts):
        if value > 0:
            ax.text(
                bar.get_width() + 0.35,
                bar.get_y() + bar.get_height() / 2,
                f"{value}",
                va='center',
                ha='left',
                fontsize=16,
                fontfamily='Garamond'
            )

# Axis labels (bold, size 22)
ax.set_xlabel("Number of distinct paper entries", fontsize=22, fontweight='bold', fontfamily='Garamond')
ax.set_ylabel("Real-time simulation platform / hardware", fontsize=22, fontweight='bold', fontfamily='Garamond')

# Tick label formatting
ax.set_yticks(y)
ax.set_yticklabels(platforms)
ax.tick_params(axis='both', labelsize=20)
for label in ax.get_xticklabels() + ax.get_yticklabels():
    label.set_fontfamily('Garamond')
    label.set_fontsize(20)

# X-axis range
ax.set_xlim(0, 36)
ax.set_xticks(range(0, 36, 5))

# Light grid for readability
ax.grid(axis='x', linestyle='--', alpha=0.5)
ax.set_axisbelow(True)

# Remove top and right spines for a cleaner look
for spine in ['top', 'right']:
    ax.spines[spine].set_visible(False)

# Legend (without frame, Garamond)
ax.legend(title='Publication year', loc='lower right', frameon=False,
          prop={'family': 'Garamond', 'size': 22},
          title_fontproperties={'family': 'Garamond', 'size': 22})

plt.tight_layout()

# Save as PDF (vector output, fonts embedded)
plt.savefig("platform_use_by_year_bar.pdf", format='pdf', bbox_inches='tight')
plt.show()

