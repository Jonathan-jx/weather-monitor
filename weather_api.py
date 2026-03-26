import requests
import json

# 配置信息
API_KEY = "81e246450a894832bf525a2e758aa640"
CITY_CODE = "101280800"  # 佛山城市代码


def get_weather_now(city_code=CITY_CODE):
    """
    调用和风天气实时天气API
    返回：天气数据字典，如果失败返回None
    """
    # 使用你的专属API Host
    url = f"https://mq6yw257mn.re.qweatherapi.com/v7/weather/now?location={city_code}&key={API_KEY}"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        data = response.json()

        if data.get('code') == '200':
            weather_data = data.get('now', {})
            print("✅ API调用成功！")
            return weather_data
        else:
            print(f"❌ API返回错误码: {data.get('code')}")
            return None

    except requests.exceptions.Timeout:
        print("❌ 请求超时，请检查网络")
        return None
    except requests.exceptions.RequestException as e:
        print(f"❌ 网络请求失败: {e}")
        return None


def display_weather(weather_data):
    """格式化显示天气数据"""
    if weather_data:
        print("\n========== 实时天气 ==========")
        print(f"温度: {weather_data.get('temp')}°C")
        print(f"体感温度: {weather_data.get('feelsLike')}°C")
        print(f"天气: {weather_data.get('text')}")
        print(f"风向: {weather_data.get('windDir')}")
        print(f"风力: {weather_data.get('windScale')}级")
        print(f"湿度: {weather_data.get('humidity')}%")
        print(f"能见度: {weather_data.get('vis')}km")
        print("===============================\n")
    else:
        print("暂无天气数据")


# 测试代码
if __name__ == "__main__":
    print("正在获取佛山实时天气...")
    weather = get_weather_now()
    display_weather(weather)