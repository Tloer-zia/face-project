import time
import asyncio
import aiohttp
import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

TEST_IMAGE_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "static", "images", "images.jpg")
BASE_URL = "http://localhost:8000"


def test_single_request_time():
    import requests
    
    with open(TEST_IMAGE_PATH, "rb") as f:
        start_time = time.time()
        response = requests.post(f"{BASE_URL}/detect", files={"file": ("images.jpg", f, "image/jpeg")})
        end_time = time.time()
    
    elapsed = end_time - start_time
    assert response.status_code == 200
    print(f"✅ 单次请求处理时间: {elapsed:.4f} 秒")
    return elapsed


async def async_request(session, image_data):
    start_time = time.time()
    form = aiohttp.FormData()
    form.add_field('file', image_data, filename='images.jpg', content_type='image/jpeg')
    async with session.post(f"{BASE_URL}/detect", data=form) as response:
        end_time = time.time()
        status = response.status
        elapsed = end_time - start_time
        return status, elapsed


async def test_concurrent_requests(concurrent_count=10):
    with open(TEST_IMAGE_PATH, "rb") as f:
        image_data = f.read()
    
    tasks = []
    async with aiohttp.ClientSession() as session:
        for i in range(concurrent_count):
            tasks.append(async_request(session, image_data))
        
        start_time = time.time()
        results = await asyncio.gather(*tasks)
        end_time = time.time()
    
    total_elapsed = end_time - start_time
    success_count = sum(1 for status, _ in results if status == 200)
    
    print(f"✅ 并发 {concurrent_count} 个请求测试通过")
    print(f"   - 总耗时: {total_elapsed:.4f} 秒")
    print(f"   - 成功数: {success_count}/{concurrent_count}")
    print(f"   - 平均响应时间: {total_elapsed/concurrent_count:.4f} 秒")
    
    assert success_count == concurrent_count
    return total_elapsed, success_count


def run_performance_tests():
    print("=" * 60)
    print("📊 性能测试")
    print("=" * 60)
    
    print("\n1. 单次请求处理时间测试")
    print("-" * 40)
    single_time = test_single_request_time()
    
    print("\n2. 并发处理能力测试 (10个并发)")
    print("-" * 40)
    total_time, success_count = asyncio.run(test_concurrent_requests(10))
    
    print("\n" + "=" * 60)
    print("📈 性能测试报告")
    print("=" * 60)
    print(f"单次请求处理时间: {single_time:.4f} 秒")
    print(f"10个并发请求总耗时: {total_time:.4f} 秒")
    print(f"10个并发请求平均响应时间: {total_time/10:.4f} 秒")
    print(f"并发成功率: {success_count}/10")
    print("=" * 60)
    
    if single_time < 5.0 and success_count == 10:
        print("\n🎉 所有性能测试通过！")
    else:
        print("\n⚠️ 部分性能指标未达标")


if __name__ == "__main__":
    run_performance_tests()