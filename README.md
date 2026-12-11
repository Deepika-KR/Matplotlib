# 📊 Matplotlib Basics: Data Visualization with Python

A beginner-friendly collection of **Python scripts** that teach the most common chart types in **[Matplotlib](https://matplotlib.org/)**, Python's most popular plotting library. Each script is short, focused on one chart type, and uses simple real-world examples like **monthly sales**, **course enrollments**, and **student marks**.

> 🎯 Perfect for anyone starting out with data visualization or preparing for data analysis and machine learning.

---

## 📚 What's Inside

| # | Script | Chart Type | Example | Key Functions |
|---|--------|-----------|---------|---------------|
| 1 | `1. Monthly_Sales_Report.py` | 📈 Line chart | Sales by month | `plt.plot()` with `marker`, `linestyle`, `color` |
| 2 | `2. Students_Marks_Chart.py` | 📊 Horizontal bar chart | Course enrollment report | `plt.barh()` (or `plt.bar()` for vertical) |
| 3 | `3. Pie_Chart.py` | 🥧 Pie chart | Course enrollment share | `plt.pie()` with `labels`, `autopct` |
| 4 | `4. Scatter_Plot.py` | ⚬ Scatter plot | Study hours vs. marks | `plt.scatter()` |
| 5 | `5. Histogram.py` | 📶 Histogram | Marks distribution | `plt.hist()` |
| 6 | `6. Multiline_Charts_Comparison.py` | 📈📈 Multi-line chart | Python vs. Java course sales | `plt.plot()` ×2, `plt.legend()`, `plt.grid()` |

---

## 🧠 Concepts Covered

- Creating charts with `matplotlib.pyplot`
- Adding **titles** and **axis labels** (`plt.title()`, `plt.xlabel()`, `plt.ylabel()`)
- Customizing lines with **markers**, **line styles**, and **colors**
- Showing **percentages** on pie charts (`autopct="%1.1f%%"`)
- Comparing several data series with **legends**
- Adding **grid lines** for readability
- Choosing the right chart for your data

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| [Python](https://www.python.org/) | Programming language |
| [Matplotlib](https://matplotlib.org/) | Plotting and data visualization |

---

## 📁 Project Structure

```
Matplotlib/
├── 1. Monthly_Sales_Report.py          # Line chart
├── 2. Students_Marks_Chart.py          # Horizontal bar chart
├── 3. Pie_Chart.py                     # Pie chart
├── 4. Scatter_Plot.py                  # Scatter plot
├── 5. Histogram.py                     # Histogram
├── 6. Multiline_Charts_Comparison.py   # Multi-line comparison chart
└── requirements.txt                    # Python dependencies
```

---

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/Matplotlib.git
cd Matplotlib
```

### 2. Create and activate a virtual environment (optional)

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run any script

The file names contain spaces, so put them in **quotes**:

```bash
python "1. Monthly_Sales_Report.py"
python "2. Students_Marks_Chart.py"
python "3. Pie_Chart.py"
python "4. Scatter_Plot.py"
python "5. Histogram.py"
python "6. Multiline_Charts_Comparison.py"
```

Each chart opens in a new window. **Close the window** to end the script (or to see the next chart).

> 💡 `1. Monthly_Sales_Report.py` shows **two charts**: first a basic line plot, then the styled "Sales by Month" chart after you close the first one.

---

## 📖 Chart Guide: When to Use What

| Chart | Best for | Example in this repo |
|-------|----------|---------------------|
| 📈 **Line** | Trends over time | Monthly sales |
| 📊 **Bar** | Comparing categories | Students per course |
| 🥧 **Pie** | Parts of a whole (percentages) | Share of enrollments |
| ⚬ **Scatter** | The relationship between two numbers | Study hours vs. marks |
| 📶 **Histogram** | The distribution of values | How marks are spread |
| 📈📈 **Multi-line** | Comparing trends side by side | Python vs. Java sales |

---

## 🔮 What to Learn Next

- **Subplots**: several charts in one figure with `plt.subplots()`
- **Saving charts** as images with `plt.savefig("chart.png")`
- **Styles**: `plt.style.use("ggplot")`
- **Annotations**: labels on bars and points
- **Seaborn**: statistical charts built on Matplotlib
- **Plotting from pandas** DataFrames with `df.plot()`

---

## 🤝 Contributing

Contributions are welcome! Feel free to add new chart examples and open a pull request.

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

⭐ If this repo helped you learn Matplotlib, give it a star!
