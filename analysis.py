import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np
import warnings
warnings.filterwarnings('ignore')

# ============================================================
# SALES DATA ANALYSIS PROJECT
# Author: Rohit Thakur | BCA 5th Semester
# ============================================================

df = pd.read_csv('sales_data.csv')
df['Date'] = pd.to_datetime(df['Date'])
df['Month'] = df['Date'].dt.strftime('%b')
df['Month_Num'] = df['Date'].dt.month

print("=" * 50)
print("   SALES DATA ANALYSIS - ROHIT THAKUR")
print("=" * 50)
print(f"\nTotal Records    : {len(df)}")
print(f"Total Sales      : ₹{df['Sales'].sum():,.0f}")
print(f"Average Order    : ₹{df['Sales'].mean():,.0f}")
print(f"Max Order        : ₹{df['Sales'].max():,.0f}")
print(f"Min Order        : ₹{df['Sales'].min():,.0f}")

print("\n--- Sales by Category ---")
cat_sales = df.groupby('Category')['Sales'].sum().sort_values(ascending=False)
for cat, val in cat_sales.items():
    print(f"  {cat:<20}: ₹{val:>10,.0f}")

print("\n--- Sales by Region ---")
reg_sales = df.groupby('Region')['Sales'].sum().sort_values(ascending=False)
for reg, val in reg_sales.items():
    print(f"  {reg:<10}: ₹{val:>10,.0f}")

print("\n--- Top 5 Products ---")
top5 = df.groupby('Product')['Sales'].sum().sort_values(ascending=False).head(5)
for prod, val in top5.items():
    print(f"  {prod:<25}: ₹{val:,.0f}")

# ============================================================
# VISUALIZATION
# ============================================================
fig = plt.figure(figsize=(16, 12))
fig.patch.set_facecolor('#F8F9FA')

colors_main = ['#1F4E79', '#2E75B6', '#4472C4', '#70AD47', '#ED7D31']
colors_region = ['#1F4E79', '#2E75B6', '#70AD47', '#ED7D31']

# --- 1. Monthly Sales Trend ---
ax1 = fig.add_subplot(2, 3, 1)
monthly = df.groupby(['Month_Num', 'Month'])['Sales'].sum().reset_index().sort_values('Month_Num')
ax1.plot(monthly['Month'], monthly['Sales'], color='#1F4E79', linewidth=2.5, marker='o', markersize=6)
ax1.fill_between(range(len(monthly)), monthly['Sales'], alpha=0.15, color='#1F4E79')
ax1.set_title('Monthly Sales Trend', fontweight='bold', fontsize=11, color='#1F4E79')
ax1.set_ylabel('Sales (₹)', fontsize=9)
ax1.tick_params(axis='x', rotation=45, labelsize=8)
ax1.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f'₹{x/1000:.0f}K'))
ax1.set_facecolor('#FFFFFF')
ax1.grid(axis='y', alpha=0.3)
ax1.set_xticks(range(len(monthly)))
ax1.set_xticklabels(monthly['Month'])

# --- 2. Sales by Category (Bar) ---
ax2 = fig.add_subplot(2, 3, 2)
cat_sales_sorted = cat_sales.sort_values()
bars = ax2.barh(cat_sales_sorted.index, cat_sales_sorted.values, color=colors_main[:len(cat_sales_sorted)], edgecolor='white')
ax2.set_title('Sales by Category', fontweight='bold', fontsize=11, color='#1F4E79')
ax2.set_xlabel('Sales (₹)', fontsize=9)
ax2.xaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f'₹{x/1000:.0f}K'))
ax2.set_facecolor('#FFFFFF')
ax2.grid(axis='x', alpha=0.3)
for bar, val in zip(bars, cat_sales_sorted.values):
    ax2.text(val + 500, bar.get_y() + bar.get_height()/2, f'₹{val/1000:.0f}K', va='center', fontsize=8)

# --- 3. Region Pie Chart ---
ax3 = fig.add_subplot(2, 3, 3)
wedges, texts, autotexts = ax3.pie(reg_sales.values, labels=reg_sales.index,
    autopct='%1.1f%%', colors=colors_region, startangle=90,
    wedgeprops={'edgecolor': 'white', 'linewidth': 2})
for text in autotexts:
    text.set_fontsize(9)
ax3.set_title('Sales by Region', fontweight='bold', fontsize=11, color='#1F4E79')

# --- 4. Payment Method Distribution ---
ax4 = fig.add_subplot(2, 3, 4)
pay = df['Payment_Method'].value_counts()
bars2 = ax4.bar(pay.index, pay.values, color=['#1F4E79','#2E75B6','#4472C4','#70AD47'], edgecolor='white')
ax4.set_title('Payment Method Usage', fontweight='bold', fontsize=11, color='#1F4E79')
ax4.set_ylabel('Number of Orders', fontsize=9)
ax4.set_facecolor('#FFFFFF')
ax4.grid(axis='y', alpha=0.3)
ax4.tick_params(axis='x', rotation=15, labelsize=8)
for bar in bars2:
    ax4.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.3,
             str(int(bar.get_height())), ha='center', fontsize=9, fontweight='bold')

# --- 5. Top 5 Products ---
ax5 = fig.add_subplot(2, 3, 5)
top5_sorted = top5.sort_values()
bars3 = ax5.barh(top5_sorted.index, top5_sorted.values, color='#2E75B6', edgecolor='white')
ax5.set_title('Top 5 Products by Sales', fontweight='bold', fontsize=11, color='#1F4E79')
ax5.set_xlabel('Sales (₹)', fontsize=9)
ax5.xaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f'₹{x/1000:.0f}K'))
ax5.set_facecolor('#FFFFFF')
ax5.grid(axis='x', alpha=0.3)

# --- 6. Age Group Analysis ---
ax6 = fig.add_subplot(2, 3, 6)
df['Age_Group'] = pd.cut(df['Customer_Age'], bins=[18,25,35,45,55], labels=['18-25','26-35','36-45','46-55'])
age_sales = df.groupby('Age_Group', observed=True)['Sales'].sum()
bars4 = ax6.bar(age_sales.index, age_sales.values, color=['#70AD47','#1F4E79','#2E75B6','#ED7D31'], edgecolor='white')
ax6.set_title('Sales by Age Group', fontweight='bold', fontsize=11, color='#1F4E79')
ax6.set_ylabel('Sales (₹)', fontsize=9)
ax6.set_xlabel('Age Group', fontsize=9)
ax6.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f'₹{x/1000:.0f}K'))
ax6.set_facecolor('#FFFFFF')
ax6.grid(axis='y', alpha=0.3)

# Main Title
fig.suptitle('Sales Data Analysis Dashboard\nRohit Thakur | BCA 5th Semester',
             fontsize=14, fontweight='bold', color='#1F4E79', y=1.01)

plt.tight_layout()
plt.savefig('sales_analysis.png', dpi=150, bbox_inches='tight',
            facecolor='#F8F9FA', edgecolor='none')
plt.close()
print("\n✅ Dashboard saved: sales_analysis.png")
