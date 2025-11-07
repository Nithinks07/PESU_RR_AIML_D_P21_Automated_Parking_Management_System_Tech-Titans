# modules/payment/receipt.py
from reportlab.pdfgen import canvas

def generate_receipt(receipt_path, plate_number, hours, amount):
    c = canvas.Canvas(receipt_path)
    c.setFont("Helvetica", 14)
    c.drawString(50, 750, "Smart Parking System - Payment Receipt")
    c.drawString(50, 720, f"Vehicle Number: {plate_number}")
    c.drawString(50, 700, f"Total Hours Parked: {hours} Hrs")
    c.drawString(50, 680, f"Total Amount Paid: ₹{amount}")
    c.drawString(50, 650, "Thank you for using Smart Parking!")
    c.save()
    return receipt_path
