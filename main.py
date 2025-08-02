from multi_tool_agent.agent import get_weather_indonesia

while True:
    city = input("Kota mana yang ingin kamu cek suhunya? (ketik 'exit' untuk keluar): ")
    if city.lower() == "exit":
        break
    result = get_weather_indonesia(city)
    print(result["report"] if result["status"] == "success" else result["error_message"])
