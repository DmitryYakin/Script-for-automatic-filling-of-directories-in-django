import pandas as pd


def parseName(s):
    name = s.split(' ')
    if len(name) > 1:
        return ' '.join(name[1:])
    else:
        return s


def parseDistrict(s):
    name = s.split(' ')
    if len(name) > 1:
        return s
    else:
        if s[-1] == 'й':
            return s + ' округ'
        if s[-1] == 'е':
            return  s + ' сельское посление'
        else:
            print('-', s)
            return s



data = pd.read_csv('data-20240501-structure-20150128.csv', encoding='windows-1251', low_memory=False, delimiter=';')

# print(data.columns)
# print(data.head)

codes = data['code'].values
names = data['name'].values
okato = data['c1'].values

print(codes[:5], len(codes))
print(names[:5], len(names))

cities = []
city = ''
region = ''
last = 1
for i in range(len(codes)):
    if codes[i] == 1:
        if last == 2:
            region = ''
        region += '/' + names[i].replace(',', ' ')

    if codes[i] == 2:
        if 'Населенные пункты' in names[i]:
            region += '/' + names[i].replace(',', ' ')
        else:
            cities.append({'OKATO': okato[i],
                           'city': parseName(names[i]),
                           'district': region})
    # print(i, end='\r')
    last = codes[i]
print('done')
pd.DataFrame(cities).to_csv('city_districts.csv', index=False)