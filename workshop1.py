qu = int(input("ใส่จำนวนปืนที่รับมา : "))
cp = float(input("ต้นทุนกี่บาท : "))
sp = float(input("ราคาขายกี่บาท : "))
tm = int(input("ลูกน้องกี่คน : "))
cost = qu * cp
income = qu * sp
profit = income - cost
boss = profit * 0.2
remain = profit - boss
luknong = remain / tm
print("ต้นทุนรวม : ", cost,"บาท")
print("รายได้รวม : ", income,"บาท") 
print("กำไร : ", profit,"บาท")
print("เงินที่ให้กับหัวหน้า : ", boss,"บาท")
print("เงินที่เหลือ : ", remain,"บาท")
print("เงินต่อคน : ", luknong,"บาท")

