import random
import sys

count = 1
lucky_number = random.randint(0, 99)
print(lucky_number)
while count <= 6 :
    guess = int(input(f"Lượt đoán {count} - Nhập số của bạn: "))
    if guess == lucky_number:
        print("Chúc mừng! Bạn đã đoán chính xác số may mắn!")
        sys.exit()
    count += 1
    if count == 6:
        print("--- TRÒ CHƠI KẾT THÚC ---")
        break

    

