import pandas as pd

def getDistrict(districts, name):
    dis = districts[districts['city'] == name]
    # print(dis)
    if len(dis) > 0:
        return dis['district'].values[0]
    else:
        return 'Район не указан'


def isValid(name):
    name = name.lower()
    banned = ['детск', 'ребен', 'детей']
    for ban in banned:
        if ban in name:
            return 'false'

    return 'true'

def selectDistrict(district):
    print('Select district from list down below or type it. Leave empty to skip')
    districts = district.split('/')
    try:
        districts.remove('')
    except:
        print('', end ='')
        
    for i, dis in enumerate(districts):
        print(f'{i}: {dis}')

    repl = ''

    while True:
        repl = input('> ')
        try:
            repl = int(repl)
        except:
            print('Custom ', end='')

        if type(repl) == int:
            if repl < len(districts):
                repl = districts[repl]
                break

        elif repl == '':
            repl = district
            break
        else:
            break

    print(f'replacing with {repl}')
    return repl



def canHavePeople(name):
    name = name.lower()
    based = ['больница', "поликлиника", 'родилн']
    for base in based:
        if base in name:
            return 'true'

    return 'false'

def correctName(smallName, up=True):
    flag = True
    AAA = smallName.split(' ')
    replacement = ''
    if len(AAA) > 1:
        for word in AAA:
            if len(word) > 5:
                word = word.lower()
                if flag and up:
                    word = word.capitalize()
                    flag = False
            replacement += word + ' '
        smallName = replacement
    print(smallName)
    return smallName
def parseAnalytics(s):
    name = s.split('"')
    if len(name) > 1:
        if len(name) == 2:
            return (correctName(name[1]) + ' ' + name[0])
        if len(name) > 2:
            return correctName(name[1]) + ' ' + correctName(name[2], False) + ' ' + name[0]
    else:
        return s



data = pd.read_csv('1.2.643.5.1.13.13.11.1461_6.1454.csv', delimiter=';', low_memory=False)
# print(data.columns)

# Камчатский край
x = input('enter region: ')

districts = pd.read_csv('city_districts.csv')
districts = districts[districts['OKATO'] == int(input('enter okato: '))]

data = data[data['regionName'] == x]
data = data[data['deleteDate'].isna()]
data = data[data['moDeptName'] == 'Органы исполнительной власти субъектов Российской Федерации, осуществляющие функции в области здравоохранения']
data = data[data['medicalSubjectName'] != 'Фармацевтическая организация']

data.to_csv(f"{x.replace('/', '')}.csv")

hospitals = []

for i, row in data.iterrows():
    hospitals.append({'name': row['nameFull'],
                    #   'is_active': 'true',
                      'code': row['oid'],
                      'short_name': row['nameShort'],
                      'region_code': row['regionId'],
                      'region_id': row['regionId'],
                    #   'region_name': row['regionName'],
                      'people_number': 999999,
                      'district_name': getDistrict(districts, row['areaName']),
                      'is_state': 'true',
                      'head_physician': row['founder'],
                      'analytics_name': parseAnalytics(row['nameShort']).strip(),
                      'Is_connected': isValid(row['nameFull']),
                      'may_have_attached_people': canHavePeople(row['nameFull'])})

hospitals = pd.DataFrame(hospitals)

districts = hospitals['district_name'].unique()
# print('Enter replacement name for districts, leave empty to skip', len(districts))
for dis in districts:
    repl = selectDistrict(dis)
    # print()
    if repl:
        hospitals = hospitals.replace(dis, repl)


hospitals.to_csv(f"{x.replace('/', '')} nsi_hospitals.csv", index=False)