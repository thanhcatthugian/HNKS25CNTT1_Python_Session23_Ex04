import random
import string
def generate_assignment_code(length = 4):
    print("--- SINH MÃ BÀI TẬP ---")
    characters = string.ascii_letters + string.digits
    random_code = "".join(random.choices(characters,k=length))
    print(f"Mã bài tập của bạn là: PY-{random_code.upper()}")