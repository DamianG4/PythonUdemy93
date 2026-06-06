import requests
import pandas as pd

url = "https://stats.nba.com/stats/leagueLeaders?LeagueID=00&PerMode=PerGame&Scope=S&Season=2025-26&SeasonType=Regular%20Season&StatCategory=PTS"

headers = {
    'Host': 'stats.nba.com',
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/111.0.0.0 Safari/537.36',
    'Accept': 'application/json, text/plain, */*',
    'Referer': 'https://www.nba.com/',
    'Origin': 'https://www.nba.com',
}

response = requests.get(url, headers=headers)
data = response.json()

columns = data['resultSet']['headers']
rows = data['resultSet']['rowSet']

df = pd.DataFrame(rows, columns=columns)
df.to_csv('nba_player_stats.csv', index=False)
print("Scraping complete. Data saved to nba_player_stats.csv")