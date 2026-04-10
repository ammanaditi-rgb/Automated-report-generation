import pandas as pd
from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet

# Read data
data = pd.read_csv("data.csv")

# Analyze
average_marks = data["Marks"].mean()
max_marks = data["Marks"].max()
min_marks = data["Marks"].min()

# Create PDF
doc = SimpleDocTemplate("report.pdf")
styles = getSampleStyleSheet()

content = []

content.append(Paragraph("Student Report", styles['Title']))
content.append(Paragraph(f"Average Marks: {average_marks}", styles['Normal']))
content.append(Paragraph(f"Highest Marks: {max_marks}", styles['Normal']))
content.append(Paragraph(f"Lowest Marks: {min_marks}", styles['Normal']))

# Add student data
for index, row in data.iterrows():
    content.append(Paragraph(f"{row['Name']} scored {row['Marks']}", styles['Normal']))

doc.build(content)

print("PDF Generated Successfully!")