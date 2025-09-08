import pandas as pd
import re

path = 'Владимирская область nsi_hospitals.csv'

data = pd.read_csv(path)
analytics = data['analytics_name'].unique()

for name in analytics:
    data = data.replace(name, ' '.join(name.split()))
    # print(name, ' '.join(name.split()))

if input('Contract y/n ') == 'y':
    regex = re.compile(r'.*\"(.*)\".*')
    print('Using contract')
    contract = pd.read_csv('Контракт КОМИ.csv')['MO'].values
    contract = [regex.search(x).group(1).lower() for x in contract]
    print('MO`s', len(contract))
    data['Is_connected'] = 'false'
    isConnected = data['Is_connected'].values
    # print(contract)

    for i, row in data.iterrows():
        name = regex.search(row['name']).group(1).lower()
        try:
            nameShort = regex.search(row['short_name']).group(1).lower()
        except:
            nameShort = 'net takogo'

        # print(name)
        if name in contract:
            print(name, 'happy!')
            contract.remove(name)
            isConnected[i] = 'true'

        if nameShort in contract:
            print(name, 'happy!')
            contract.remove(nameShort)
            isConnected[i] = 'true'

    data['Is_connected'] = isConnected
    print('Leftovers', contract)

data.to_csv(path, index=False)
