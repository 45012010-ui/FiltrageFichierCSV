import pandas as pand
targetPage="Geological history of Earth"
#targetPage="Video game genre"
listPages=[]
df = pand.read_csv('links_export_old.csv')

for index, row in df.iterrows():
    if row['source_title']==targetPage:
        if row['target_title'] not in listPages:
            listPages.append(row['target_title'])
    
    elif row['target_title']==targetPage:
        if row['source_title'] not in listPages:
            listPages.append(row['source_title'])

df = df.drop(df[(~df.source_title.isin(listPages)) &
                            (~df.target_title.isin(listPages))].index)
df.to_csv('output_15k.csv', index=False)