from fpdf import FPDF
name=input("What is your name? ")
pdf=FPDF()
pdf.add_page()
pdf.set_font("Arial", size=16)
pdf.cell(50,10,"CS50 Shirtificate")
pdf.image("shirtificate.png", x=80,y=20,w=50)
pdf.cell(85,25,f"{name}took CS50")
pdf.output("shirtificate.pdf")


