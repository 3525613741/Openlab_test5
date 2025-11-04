import time
import random

def send_verification_code(phone_number):
    """同步发送验证码（模拟网络延迟）"""
    code = random.randint(100000, 999999)
    print(f"Sending verification code {code} to {phone_number}")
    time.sleep(1)  # 模拟1秒网络延迟（同步阻塞）
    return code

def main(phone_numbers):
    results = []
    for phone in phone_numbers:
        code = send_verification_code(phone)
        results.append(code)
    return results

if __name__ == "__main__":
    phone_numbers = [f"138000000{i}" for i in range(10)]  # 10个测试手机号
    start_time = time.time()
    
    codes = main(phone_numbers)
    
    end_time = time.time()
    print("\nVerification codes:", codes)
    print(f"Total time taken: {end_time - start_time:.2f} seconds")