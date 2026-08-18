# โปรแกรมคำนวณการแลกเปลี่ยนสกุลเงิน (รองรับ 15 สกุลเงิน)

EXCHANGE_RATES = {
    # สกุลเงินหลัก & เอเชีย
    "THB": 1.00,  # บาทไทย
    "USD": 34.50,  # ดอลลาร์สหรัฐ
    "EUR": 37.50,  # ยูโร
    "GBP": 44.00,  # ปอนด์สเตอร์ลิง
    "JPY": 0.23,  # เยนญี่ปุ่น
    "CNY": 4.80,  # หยวนจีน
    "KRW": 0.025,  # วอนเกาหลีใต้
    "HKD": 4.40,  # ดอลลาร์ฮ่องกง
    "SGD": 25.50,  # ดอลลาร์สิงคโปร์
    "TWD": 1.10,  # ดอลลาร์ไต้หวัน
    # สกุลเงินอื่นๆ
    "AUD": 22.50,  # ดอลลาร์ออสเตรเลีย
    "NZD": 20.80,  # ดอลลาร์นิวซีแลนด์
    "CAD": 25.20,  # ดอลลาร์แคนาดา
    "CHF": 39.00,  # ฟรังก์สวิส
    "MYR": 7.80,  # ริงกิตมาเลเซีย
}


def main():
    print("========================================")
    print("   โปรแกรมคำนวณการแลกเปลี่ยนสกุลเงิน   ")
    print("========================================")
    print("สกุลเงินที่รองรับ:")
    print("THB, USD, EUR, GBP, JPY, CNY, KRW, HKD")
    print("SGD, TWD, AUD, NZD, CAD, CHF, MYR\n")

    # 1. รับค่าสกุลเงินต้นทาง (วนลูปจนกว่าจะพิมพ์ถูก)
    while True:
        from_curr = input("ระบุสกุลเงินต้นทาง (เช่น USD, JPY): ").strip().upper()
        if from_curr in EXCHANGE_RATES:
            break
        print(f"ขออภัย ไม่มีสกุลเงิน '{from_curr}' ในระบบ กรุณาพิมพ์ใหม่")

    # 2. รับค่าสกุลเงินปลายทาง (วนลูปจนกว่าจะพิมพ์ถูก)
    while True:
        to_curr = input("ระบุสกุลเงินปลายทาง (เช่น EUR, THB): ").strip().upper()
        if to_curr in EXCHANGE_RATES:
            break
        print(f"ขออภัย ไม่มีสกุลเงิน '{to_curr}' ในระบบ กรุณาพิมพ์ใหม่")

    # 3. รับจำนวนเงิน (วนลูปจนกว่าจะใส่ตัวเลขที่ถูกต้อง)
    while True:
        try:
            amount = float(input(f"กรอกจำนวนเงิน ({from_curr}): "))
            if amount > 0:
                break
            print("จำนวนเงินต้องมากกว่า 0 กรุณาพิมพ์ใหม่")
        except ValueError:
            print("กรุณากรอกเฉพาะตัวเลขเท่านั้น กรุณาพิมพ์ใหม่")

    # 4. คำนวณผ่าน THB เป็นสกุลเงินกลาง
    amount_in_thb = amount * EXCHANGE_RATES[from_curr]
    final_result = amount_in_thb / EXCHANGE_RATES[to_curr]

    print("\n----------------------------------------")
    print(f"ผลลัพธ์: {amount:,.2f} {from_curr} = {final_result:,.2f} {to_curr}")
    print("----------------------------------------")


if __name__ == "__main__":
    main()
