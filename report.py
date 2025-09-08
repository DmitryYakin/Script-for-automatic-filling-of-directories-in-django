import pandas as pd


def yesno(s):
    print(s)
    if s:
        return 'Да'
    else:
        return 'Нет'


data = pd.read_excel('Владимирская область nsi_hospitals.ods')
print(data)

report = []

for i, row in data.iterrows():
    report.append({
        'OID': row['code'],
        'Название медицинской организации': row['name'],
        'Оказывают первичную медико-санитарную помощь / Подключение к СППВР': yesno(row['Is_connected']),
        'Может иметь прикрепленное население': yesno(row['may_have_attached_people'])
    })

reg = data['region_name'].values[0]

pd.DataFrame(report).to_csv(f'Отчет {reg}.csv', index=False)

