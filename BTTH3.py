invoice_count = int(input("Nhập số lượng hóa đơn: "))

max_invoice = 0
min_invoice = 0

for i in range(invoice_count):
    invoice_value = float(input("Nhập giá trị hóa đơn " + str(i + 1) + ": "))

    if i == 0:
        max_invoice = invoice_value
        min_invoice = invoice_value
    else:
        if invoice_value > max_invoice:
            max_invoice = invoice_value

        if invoice_value < min_invoice:
            min_invoice = invoice_value

print("Hóa đơn lớn nhất:", max_invoice)
print("Hóa đơn nhỏ nhất:", min_invoice)