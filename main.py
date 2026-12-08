# Level #14
# IS 303 - Hilton
# Rylek Staker

#importing requests, beautiful soup, urljoin, pandas, and my TeamSeason class
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import pandas as pd

from team_season import TeamSeason


#getting the text out of one cell in the row
def get_cell(row, class_name):
    return row.select_one(f"td.{class_name}").get_text(strip=True)


#turning the text into a number, older seasons have blank OT losses so those are 0
def to_number(text):
    if text == "":
        return 0
    else:
        return int(text)


#start on the first page (using page_num=1 so the Next link doesn't send us back to page 1)
next_url = "https://www.scrapethissite.com/pages/forms/?page_num=1"
page_number = 1

#list to hold every TeamSeason object
teams = []


#keep going while there is another page
while next_url is not None:

    print(f"Scraping page {page_number}...")

    current_url = next_url

    #download the page and stop if it fails
    response = requests.get(current_url, timeout=10)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    #find every team row in the stats table
    team_rows = soup.select("table.table tr.team")

    for row in team_rows:

        #pull the stats out of the row and turn them into numbers
        name = get_cell(row, "name")
        year = to_number(get_cell(row, "year"))
        wins = to_number(get_cell(row, "wins"))
        losses = to_number(get_cell(row, "losses"))
        ot_losses = to_number(get_cell(row, "ot-losses"))
        win_pct = float(get_cell(row, "pct"))
        goals_for = to_number(get_cell(row, "gf"))
        goals_against = to_number(get_cell(row, "ga"))

        #make the TeamSeason object and add it to the list
        team = TeamSeason(
            name,
            year,
            wins,
            losses,
            ot_losses,
            win_pct,
            goals_for,
            goals_against
        )

        teams.append(team)

    #look for the Next link, the last page doesn't have one
    next_link = soup.select_one("a[aria-label='Next']")

    if next_link:
        next_url = urljoin(current_url, next_link["href"])
        page_number += 1
    else:
        next_url = None


#using the class methods to find the winning records and the best teams
winning_count = 0
most_wins = teams[0]
best_pct = teams[0]
best_diff = teams[0]

for team in teams:

    if team.is_winning_record():
        winning_count += 1

    if team.wins > most_wins.wins:
        most_wins = team

    if team.win_pct > best_pct.win_pct:
        best_pct = team

    if team.goal_differential() > best_diff.goal_differential():
        best_diff = team


#printing the summary
print("\nHOCKEY TEAM SUMMARY")
print(f"Scraped {page_number} pages.")
print(f"Records collected: {len(teams)}")
print(f"Team-seasons with winning records: {winning_count}")
print(f"Most wins: {most_wins.year} {most_wins.name} ({most_wins.wins} wins)")
print(f"Highest win percentage: {best_pct.year} {best_pct.name} ({best_pct.win_pct})")
print(f"Greatest goal differential: {best_diff.year} {best_diff.name} ({best_diff.goal_differential()})")


#turning each object into a dictionary
team_data = []

for team in teams:
    team_data.append(team.to_dictionary())


#making the dataframe and saving it to a csv
teams_df = pd.DataFrame(team_data)
teams_df.to_csv("hockey_team_statistics.csv", index=False)

print("\nSaved the results to hockey_team_statistics.csv.")
