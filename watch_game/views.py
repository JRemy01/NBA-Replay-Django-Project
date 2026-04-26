import pandas as pd 
from django.shortcuts import render, get_object_or_404

from .models import Game
from django.core.paginator import Paginator

import numpy as np
import base64
import requests

def my_view(request):
# CREATE A TITLE
#st.title("NBA REFERENCES")


    data_url = "https://fr.global.nba.com/stats2/league/teamstats.json?conference=All&division=All&season=2024&seasonType=2&locale=fr"
    r = requests.get(url=data_url).json()

    # GET THE DATA WE NEED
    data = r['payload']['teams']
    dataframe = data[1]['statAverage']



    # CREATE A STATS DATAFRAME
    stats = []
    #def stat_average(data):
    for i in range(30):
        stats.append( data[i]['statAverage'])
        #pd.DataFrame(dataframe,index=[1])
    #return stats

    stat = pd.DataFrame(stats)

    #stat = stat_average(data)
    #stat = pd.DataFrame(stat)


    # CREATE A TEAMS DATAFRAME
    teams = []
    #def team(data):
    for j in range(30):
        teams.append(data[j]['profile'])
    #return teams

    team_name = pd.DataFrame(teams)

    #team_name = pd.DataFrame(team(data))


    # GET THE TEAMS NAME
    team_name['team'] = team_name[['city','code']].apply(' '.join,axis=1)
    teams_name=team_name['team']
    teams_name = pd.DataFrame(teams_name)
    teams_name = teams_name.drop_duplicates()


    # JOIN THE TEAMS & STATS DATAFRAME
    nba = teams_name.join( stat)


    # ROUND THE DATAFRAME NUMBERS DATA
    nba = nba.round(1)
    nba = nba.drop(columns = ['efficiency','gamesStarted'])


    # RENAME THE DATAFRAME COLUMNS
    nba = nba.drop(columns = ['fgaPg','fgmPg','ftmPg','minsPg','tpaPg',])
    nba = nba.rename(columns = {'assistsPg': 'AST', 'blocksPg': 'BLK', 'defRebsPg': 'D REB', 'fgpct': 'FG%', 'foulsPg':'FP','ftaPg':'FTA','ftpct':'FT%','games':'G',
                            'offRebsPg':'O REB','pointsPg':'PPG','rebsPg':'RPG','stealsPg':'SPG','tppct':'3P%','turnoversPg':'TOV'})

    # RENAME THE COLUMNS
    NBA = nba.iloc[:,[0,8,4,14,7,10,1,11,3,9,2,12,6,5,13,15]]
    nba = NBA.drop(columns = 'tpmPg')

    abn = nba.round(1)

    classement = []
    for i in range(1,31,1):
        classement.append(i)

    classement = pd.DataFrame(classement, columns = ["Classement"])
    abn = classement.join(abn)
    abn = abn.rename(columns={"team": "TEAM","Classement": "RANKING"})
#abn
    #abn= nba.style.set_sticky(axis='columns')
    #return abn

#ban = year(ann)
    #abn = abn
 
    # Convert DataFrame to HTML 
    #html_table = abn.to_html(classes='table table-striped', index=False) 
 
    # Pass the HTML to the template 
    return render(request, 'dataframe.html', {'table': abn})


# Replay Page
#def content(request):
 #   contents = Game.objects.all()
  #  paginator = Paginator(contents, 12)
 #   page_number = request.GET.get('page')
 #   page_objects = paginator.get_page(page_number)
 #   return render(request,'Replay.html', {'contents':contents, 'page_objects': page_objects})


# Video Page
def watch(request,pk):
    game = get_object_or_404(Game,pk=pk)
    return render(request, 'video_page.html',{'game':game})

##def link(request):

 ##   match li:
   ##     case HRvsSK:
    ##        return liens = 'https://filemoon.to/e/ssl6p5qpd5iw/Houston_Rockets_at_Sacramento_Kings_16.01.2025.mkv'
    ##    case LCvsPTB:
    ##         return liens =


def content(request):
    contents = Game.objects.all().order_by('-id')
    #contents = reversed(contents)
    paginator = Paginator(contents,12)
    page_number = request.GET.get('page')
    page_objects = paginator.get_page(page_number)
    page_range = paginator.get_elided_page_range(number=page_number)
    return render(request,'Replay.html', {'contents':contents,'page_objects': page_objects})