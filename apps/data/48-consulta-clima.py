# Consulta Open-Meteo: requer internet, não requer chave de API.
import json,urllib.parse,urllib.request
city=input("Cidade: ")
try:
 geo="https://geocoding-api.open-meteo.com/v1/search?"+urllib.parse.urlencode({"name":city,"count":1,"language":"pt","format":"json"})
 with urllib.request.urlopen(geo,timeout=10) as r: loc=json.load(r)["results"][0]
 url="https://api.open-meteo.com/v1/forecast?"+urllib.parse.urlencode({"latitude":loc["latitude"],"longitude":loc["longitude"],"current":"temperature_2m,relative_humidity_2m,wind_speed_10m"})
 with urllib.request.urlopen(url,timeout=10) as r: data=json.load(r)["current"]
 print(loc["name"],loc.get("country","")); print("Temperatura:",data["temperature_2m"],"°C"); print("Umidade:",data["relative_humidity_2m"],"%"); print("Vento:",data["wind_speed_10m"],"km/h")
except Exception as e: print("Não foi possível consultar:",e)
