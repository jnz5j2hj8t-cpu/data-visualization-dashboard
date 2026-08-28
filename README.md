# Data Visualization Dashboard

A Python program that loads student score data from a CSV file, calculates basic statistics, and visualizes the data using different types of charts.

This project was created to practice Python fundamentals, CSV file handling, statistical calculations, data visualization, exception handling, and working with Matplotlib.

## 📷 Screenshots

### Main Menu

![Main menu](screenshot.png)

### Data Display

![Data display](screenshot_2.png)

### Statistics Results

![Statistics results](screenshot_3.png)

### Bar Chart

![Bar chart](barchart.png)

### Histogram

![Histogram](histogram.png)

### Line Graph

![Line graph](linegraph.png)

---

## ✨ Features

### 📂　CSV Data Loading

- Load student names and scores from a CSV file
- Skip empty rows
- Detect and skip invalid rows
- Prevent partial data updates during file loading
- Display the number of successfully loaded rows

### 📋 Data Display

- Display student names and scores
- Format scores to two decimal places
- Display the total number of values

### 📈 Statistical Analysis

Calculate:

- Count
- Sum
- Mean
- Median
- Minimum
- Maximum
- Range
- Variance
- Standard Deviation

### 📊 Data Visualization

Visualize student score data using:

- Bar chart
- Histogram
- Line graph

### 🖨️ Chart Export

- Save charts as PNG files
- Automatically add the `.png` extension
- Save bar charts, histograms, and line graphs

### 🗑️ Data Management

- Clear all loaded data
- Confirmation before deleting data
- Handle empty datasets safely

---

## 🛠️ Technologies Used

- Python 3
- Matplotlib
- math
- File I/O
- Exception handling

---

## 📂 Program Structure

```text
Data Visualization Dashboard
|
|- Load CSV file
|- Show data
|- Show statistics
|   |- Count
|   |- Sum
|   |- Mean
|   |- Median
|   |- Minimum
|   |- Maximum
|   |- Range
|   |- Variance
|   '- Standard Deviation
|
|- Show bar chart
|- Show histogram
|- Show line graph
|- Save chart
|   |- Bar chart
|   |- Histogram
|   '- Line chart
|
|- Clear data
'- Exit
```

---

## 📄 CSV Format

The program expects a CSV file with two columns:

```csv
Name,Score
Alice,85
Bob,72
Charlie,91
David,68
Emma,88
```

The first row is treated as the header.

Invalid rows are skipped automatically.

For example:

```csv
Name,Score
Alice,85
Bob,invalid
Charlie,91
```

The row containing `Bob,invalid` will be skipped.

---

## ▶️ How to Run

1. Clone this repository

```bash
git clone https://github.com/jnz5j2hj8t-cpu/data-visualization-dashboard.git
```

2. Open the project folder

```bash
cd data-visualization-dashboard
```

3. Install matplotlib

```bash
pip install matplotlib
```

4. Run the program

```bash
python data_visualization_dashboard.py
```

---

## 💻 Example

```text
===== Data Visualization Dashboard =====

1. Load CSV file
2. Show data
3. Show statistics
4. Show bar chart
5. Show histogram
6. Show line graph
7. Save chart
8. Clear data
9. Exit

Choice:
```

### Example Statistics Output

```text
=== Statistics Results ===

Count: 5
Sum: 404.00
Mean: 80.80
Median: 85.00
Minimum: 68.00
Maximum: 91.00
Range: 23.00
Variance: 78.96
Standard Deviation: 8.89
```

---

## 📊 Available Charts

### Bar Chart

Displays each student's score individually.

- X-axis: Student name
- Y-axis: Score

### Histogram

Displays the distribution of student scores.

- X-axis: Score 
- Y-axis: Frequency

### Line Graph

Displays student scores as a line graph with data markers.

- X-axis: Student name
- Y-axis: Score

---

## 📚 What I Learned

Through this project, I practiced:

- Organizing a Python program using functions
- Reading and processing CSV-style data
- Working with multiple related lists
- Validating and skipping invalid data
- Preventing partial data updates when loading files
- Calculating statistics without relying on a statistics library
- Creating bar charts, histograms, and line graphs with Matplotlib
- Saving charts as PNG image files
- Handling exceptions using `try/except`
- Validating user input
- Managing program flow with loops and conditional statements

---

## 🚀 Future Improvements

Possible future enhancements include:

- Use Python's built-in `csv` module
- Support additional CSV columns
- Add more statistical calculations
- Add scatter plots
- Customize chart styles
- Allow users to choose the number of histogram bins
- Export statistical results to a file
- Add sorting and filtering options
- Create an Object-Oriented Programming (OOP) version
- Build a graphical user interface (GUI)