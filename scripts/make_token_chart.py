import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path

labels = ["04-23", "04-24", "04-25", "04-26", "04-27", "04-28", "04-29"]
values = [180000, 245000, 310000, 420000, 390000, 515000, 460000]

fig, ax = plt.subplots(figsize=(9, 5), dpi=160)
ax.bar(labels, values)
ax.set_title("Token Consumption Demo")
ax.set_xlabel("Date")
ax.set_ylabel("Tokens")
ax.grid(axis="y", linestyle="--", alpha=0.35)
for i, v in enumerate(values):
    ax.text(i, v + 8000, f"{v/10000:.1f}w", ha="center", fontsize=8)

out = Path("docs/assets/token_consumption_chart.png")
out.parent.mkdir(parents=True, exist_ok=True)
fig.tight_layout()
fig.savefig(out)
print(out)
