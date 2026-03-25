import requests
import json

def get_hefeng_weather(location_id="101010100", api_key="2b98********61f48c39"):
    """
    调用和风天气 API 查询实时天气
    文档: https://dev.qweather.com/docs/api/weather/weather-now/
    
    参数:
        location_id: 城市ID (北京: 101010100, 上海: 101020100)
        api_key: 你在和风控制台申请的 Key
    """
    
    # 1. 构建请求 URL (免费订阅使用 devapi.qweather.com)
    url = "https://mu5u9wj3y2.re.qweatherapi.com/v7/weather/now"
    
    # 2. 准备请求参数
    params = {
        "location": location_id,
        #"key": api_key
    }
    
    # 3. 设置请求头 (虽然GET请求主要靠params，但带上User-Agent是好习惯)
    headers = {
        "User-Agent": "Python-Learning-Script/1.0",
        "X-QW-Api-Key":api_key
    }

    try:
        print(f"🚀 正在连接和风天气服务器 (城市ID: {location_id})...")
        
        # 发送 GET 请求，设置超时时间防止程序卡死
        response = requests.get(url, params=params, headers=headers, timeout=5)
        
        # 检查 HTTP 状态码 (200 表示网络连通成功)
        response.raise_for_status()
        
        # 解析 JSON 数据
        data = response.json()
        
        # 4. 业务逻辑判断 (和风天气有自己的 code 状态码)
        if data.get("code") == "200":
            now = data.get("now")
            
            print("\n" + "="*30)
            print(f"🏙️  城市ID: {location_id}")
            print(f"⏰  发布时间: {data.get('updateTime')}")
            print("-" * 30)
            print(f"🌤️  天气状况: {now.get('text')}")
            print(f"🌡️  实时温度: {now.get('temp')}°C")
            print(f"🌡️  体感温度: {now.get('feelsLike')}°C")
            print(f"💨  风向: {now.get('windDir')} ({now.get('windScale')}级)")
            print(f"💧  相对湿度: {now.get('humidity')}%")
            print(f"👁️  能见度: {now.get('vis')} km")
            print("="*30 + "\n")
            
            return True
        else:
            # 处理 API 返回的业务错误 (如 Key 无效、次数超限)
            error_code = data.get("code")
            error_msg = data.get("msg", "未知错误")
            print(f"❌ API 请求失败 [Code: {error_code}]: {error_msg}")
            print("💡 提示: 请检查你的 Key 是否正确，或是否超过了免费额度。")
            return False
            
    except requests.exceptions.Timeout:
        print("❌ 请求超时：网络连接太慢，请稍后重试。")
    except requests.exceptions.ConnectionError:
        print("❌ 连接错误：无法连接到和风天气服务器，请检查网络。")
    except json.JSONDecodeError:
        print("❌ 数据解析错误：服务器返回的数据格式不是有效的 JSON。")
    except Exception as e:
        print(f"❌ 发生未知异常: {e}")
    
    return False

if __name__ == "__main__":
    # ⚠️【重要】请将下方替换为你自己在和风天气控制台申请的 Key
    MY_HEFENG_KEY = "2b98********61f48c39"
    
    # 北京 LocationID: 101010100
    # 上海 LocationID: 101020100
    # 广州 LocationID: 101280101
    target_city = "101010100" 
    
    if MY_HEFENG_KEY == "你的和风天气KEY":
        print("⚠️ 警告：你还没有替换代码中的 API Key！程序将无法正常执行。")
        print("请去 https://console.qweather.com/ 申请 Key 并填入代码。")
    else:
        get_hefeng_weather(target_city, MY_HEFENG_KEY)