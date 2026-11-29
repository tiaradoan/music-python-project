# Music Data Explorer
Have you ever wondered which genres are the most popular, or couldn't find a song that matches your mood? This app explores a Spotify dataset of 114,000 songs across 114 genres. Pick a genre to see its top songs, or choose an energy level to find popular songs that match it.

**New Feature:** Youtube Wrapped

Live app: https://td-music-data.streamlit.app


## Features
### Music Data Explorer
- Pick a genre and see its 10 most popular songs
- Bar chart of the 10 most popular genres
- Energy slider to find popular songs that match your mood

### YouTube Wrapped
- Upload your own YouTube watch history (Google Takeout JSON), never saved or shared
- No file? Download a demo file and try it in seconds
- Pick a time range: all time, last month, 3 months, 6 months, or last year
- See your top year, top month, and plays per month chart
- Top 20 songs and top 20 channels
- Song history: pick a song and see a line chart of when you played it
- Trending: songs you played more last month than the month before

## Screenshots
![Table of full number of rows](images/table.png)
![Energy level slider with table](images/energy.png)
![Popularity chart](images/popularity.png)
![Chosen genres](images/genres.png)
![Wrapped overview](images/Wrapped-Overview.png)
![Wrapped top songs and top channels](images/Wrapped-Top.png)
![Wrapped song history](images/Wrapped-History.png)
![Wrapped trending](images/Wrapped-Trend.png)

## What I found
- The most popular genre is Pop-film with average popularity of 59.3 out of 100 
- The fastest genre by tempo is drum and bass with about 155BPM, followed by happy (153BPM) and hard style (147BPM)
- Happy genre scores less than sad genre in valence with 0.33 and 0.42, respectively

## Limitations
- The music filter only uses title keywords such as "Official" or "EP", so some songs are missed and some non-music videos are counted
- Short keywords can match inside words (e.g."EP" inslide "Sleep")

## What I would do next
- Spotify history support
- Click a row to see its song history
- A custom theme and feedback form

## How to run it
```
git clone https://github.com/tiaradoan/music-python-project.git
cd music-python-project
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## Built with 
- Python
- Pandas
- Streamlit
- Data source: Spotify Tracks Dataset from Kaggle

## What I learned 
- Clean up, gather and analyze data using Pandas
- Building a web app with Streamlit
- Using Git and deploying
- Clean messy data with regex
- Working with dates such as monthly counts, time ranges, comparing two months (Trending)
- Multipage Streamlit apps and file uploads
- Generating fake test data with Python (random, json) to protect real user data