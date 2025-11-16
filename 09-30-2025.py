import pandas
import os
import numpy as np

def data_load():
##load data from github repo##
    cranes = pandas.read_csv('https://raw.githubusercontent.com/rfordatascience/tidytuesday/main/data/2025/2025-09-30/cranes.csv')


##clean data##
    #remove duplicates (standard practice)
    cranes2 = cranes.drop_duplicates()

    #remove rows w/ no count
    cranes2 = cranes2.dropna(subset=['observations'])
    cranes2 = cranes2.loc[(cranes2['comment'] != 'Canceled/No count')]

    #add numbered flag for those w/ uncertain count, severe interference, or bad weather
    #add 0 for those w/o flag described above
    questionable_list = ['Uncertain count','Severe interference', 'Bad weather']
    cranes2.loc[(cranes2['comment'].isin(questionable_list)) | (cranes2['weather_disruption'] == True),['questionable_flag']] = 1
    cranes2['questionable_flag'] = cranes2['questionable_flag'].fillna(0)

##save data as csv##
    #save to same dir as script
    save_dir = os.path.dirname(__file__)
    save_path = os.path.join(save_dir,"cranes_clean.csv")
    cranes2.to_csv(save_path,index=False)

if __name__ == "__main__":
    data_load()
    
