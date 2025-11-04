import asyncio
import time
import random

async def send_verification_code(phone_number):
    """异步发送验证码（模拟网络延迟）"""
    code = random.randint(100000, 999999)
    print(f"Sending verification code {code} to {phone_number}")
    await asyncio.sleep(1)  # 异步等待（非阻塞）
    return code

async def main(phone_numbers):
    # 生成所有异步任务
    tasks = [send_verification_code(phone) for phone in phone_numbers]
    # 并发执行所有任务并收集结果
    results = await asyncio.gather(*tasks)
    return results

if __name__ == "__main__":
    phone_numbers = [f"138000000{i}" for i in range(10)]  # 10个测试手机号
    start_time = time.time()
    
    codes = asyncio.run(main(phone_numbers))  # 运行异步主函数
    
    end_time = time.time()
    print("\nVerification codes:", codes)
    print(f"Total time taken: {end_time - start_time:.2f} seconds")