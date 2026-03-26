from flask import Flask, render_template, request
import requests
import json
from db_helper import init_db, save_query, get_history, get_statistics

app = Flask(__name__)

# 配置信息
API_KEY = "81e246450a894832bf525a2e758aa640"
API_HOST = "mq6yw257mn.re.qweatherapi.com"

# 常用城市代码
CITY_CODES = {
    "佛山": "101280800",
    "广州": "101280101",
    "深圳": "101280601",
    "北京": "101010100",
    "上海": "101020100",
}

# 初始化数据库
init_db()


def get_weather(city_code):
    """调用天气API获取实时天气"""
    url = f"https://{API_HOST}/v7/weather/now?location={city_code}&key={API_KEY}"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()

        if data.get('code') == '200':
            return data.get('now', {})
        else:
            return None
    except:
        return None


@app.route('/')
def index():
    """首页：显示天气查询表单"""
    return render_template('index.html', weather=None, error=None, cities=CITY_CODES.keys())


@app.route('/weather', methods=['POST'])
def weather():
    """处理天气查询请求"""
    city = request.form.get('city')
    city_code = CITY_CODES.get(city)

    if not city_code:
        return render_template('index.html', error="未找到该城市", weather=None, cities=CITY_CODES.keys())

    weather_data = get_weather(city_code)

    if weather_data:
        # 保存查询记录到数据库
        save_query(city, weather_data)

        result = {
            'city': city,
            'temp': weather_data.get('temp'),
            'feels_like': weather_data.get('feelsLike'),
            'text': weather_data.get('text'),
            'wind_dir': weather_data.get('windDir'),
            'wind_scale': weather_data.get('windScale'),
            'humidity': weather_data.get('humidity'),
            'vis': weather_data.get('vis')
        }
        return render_template('index.html', weather=result, error=None, cities=CITY_CODES.keys())
    else:
        return render_template('index.html', error="获取天气失败，请稍后重试", weather=None, cities=CITY_CODES.keys())


@app.route('/history')
def history():
    """历史查询记录页面"""
    records = get_history(limit=20)
    stats = get_statistics()
    return render_template('history.html', records=records, stats=stats)


if __name__ == '__main__':
    app.run(debug=True)