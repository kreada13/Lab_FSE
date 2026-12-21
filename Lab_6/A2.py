import xml.etree.ElementTree as ET
def load_users_data():
    users = []
    try:
        tree = ET.parse('users.xml')
        root = tree.getroot()
        for elem in root.findall('user'):
            user = {}
            user['user_id'] = int(elem.find('user_id').text)
            user['name'] = elem.find('name').text
            user['age'] = int(elem.find('age').text)
            user['weight'] = int(elem.find('weight').text)
            user['fitness_level'] = elem.find('fitness_level').text
            user['workouts'] = []
            users.append(user)
    except FileNotFoundError:
        print("Файл не найден")
    return users
def load_workouts_data():
    workouts = []
    try:
        tree = ET.parse('workouts.xml')
        root = tree.getroot()
        for elem in root.findall('workout'):
            workout = {}
            workout['workout_id'] = int(elem.find('workout_id').text)
            workout['user_id'] = int(elem.find('user_id').text)
            workout['date'] = elem.find('date').text
            workout['type'] = elem.find('type').text
            workout['duration'] = int(elem.find('duration').text)
            workout['distance'] = float(elem.find('distance').text)
            workout['calories'] = int(elem.find('calories').text)
            workout['avg_heart_rate'] = int(elem.find('avg_heart_rate').text)
            workout['intensity'] = elem.find('intensity').text
            workouts.append(workout)
    except FileNotFoundError:
        print("Файл не найден")
    return workouts
def attach_workouts_to_users(users, workouts):
    for u in users:
        for w in workouts:
            if w['user_id'] == u['user_id']:
                u['workouts'].append(w)
def analyze_user_activity(users):
    stats_list = []
    for u in users:
        count = len(u['workouts'])
        cals = 0
        mins = 0
        for w in u['workouts']:
            cals = cals + w['calories']
            mins = mins + w['duration']
        hours = mins / 60
        info = {
            'name': u['name'],
            'level': u['fitness_level'],
            'count': count,
            'calories': cals,
            'hours': hours
        }
        stats_list.append(info)
    n = len(stats_list)
    for i in range(n):
        for j in range(0, n - i - 1):
            if stats_list[j]['count'] < stats_list[j + 1]['count']:
                temp = stats_list[j]
                stats_list[j] = stats_list[j + 1]
                stats_list[j + 1] = temp
    print("ТОП-3 АКТИВНЫХ ПОЛЬЗОВАТЕЛЕЙ:")
    limit = min(3, len(stats_list))
    for i in range(limit):
        item = stats_list[i]
        print(f" {i + 1}. {item['name']} ({item['level']}):")
        print("    Тренировок:", item['count'])
        print("    Калорий:", item['calories'])
        print(f"    Время: {item['hours']:.1f} часов")
    print()
def analyze_workout_types(workouts):
    total_all = len(workouts)
    if total_all == 0:
        return
    types_data = {}
    for w in workouts:
        w_type = w['type']
        if w_type not in types_data:
            types_data[w_type] = {'count': 0, 'duration': 0, 'calories': 0}
        types_data[w_type]['count'] = types_data[w_type]['count'] + 1
        types_data[w_type]['duration'] = types_data[w_type]['duration'] + w['duration']
        types_data[w_type]['calories'] = types_data[w_type]['calories'] + w['calories']
    print("РАСПРЕДЕЛЕНИЕ ПО ТИПАМ ТРЕНИРОВОК:")
    for w_type, data in types_data.items():
        count = data['count']
        percent = (count / total_all) * 100
        avg_dur = round(data['duration'] / count)
        avg_cal = round(data['calories'] / count)
        title = w_type.capitalize()
        print(f" {title}: {count} тренировок ({percent:.1f}%)")
        print(f"    Средняя длительность: {avg_dur} мин")
        print(f"    Средние калории: {avg_cal} ккал")
    print()
def find_user_workouts(users, user_name):
    for u in users:
        if u['name'].lower() == user_name.lower():
            return u['workouts']
    return []
def analyze_user(user, workouts):
    if user is None:
        print("Пользователь не найден.")
        return
    count = len(workouts)
    total_cal = 0
    total_min = 0
    total_dist = 0.0
    type_counts = {}
    for w in workouts:
        total_cal = total_cal + w['calories']
        total_min = total_min + w['duration']
        total_dist = total_dist + w['distance']
        t = w['type']
        if t not in type_counts:
            type_counts[t] = 0
        type_counts[t] = type_counts[t] + 1
    total_hours = total_min / 60
    if count > 0:
        avg_cal = round(total_cal / count)
    else:
        avg_cal = 0
    fav_type = "нет"
    max_count = 0
    for t, c in type_counts.items():
        if c > max_count:
            max_count = c
            fav_type = t
    print(f"ДЕТАЛЬНЫЙ АНАЛИЗ ДЛЯ ПОЛЬЗОВАТЕЛЯ: {user['name']}")
    print("===========================================")
    print(f"Возраст: {user['age']} лет, Вес: {user['weight']} кг")
    print(f"Уровень: {user['fitness_level']}")
    print(f"Тренировок: {count}")
    print(f"Сожжено калорий: {total_cal}")
    print(f"Общее время: {total_hours:.1f} часов")
    print(f"Пройдено дистанции: {total_dist:.1f} км")
    print(f"Средние калории за тренировку: {avg_cal}")
    print(f"Любимый тип тренировки: {fav_type}")

users_data = load_users_data()
workouts_data = load_workouts_data()
attach_workouts_to_users(users_data, workouts_data)
analyze_user_activity(users_data)
analyze_workout_types(workouts_data)
target_name = "Борис"
boris_workouts = find_user_workouts(users_data, target_name)
boris_user = None
for u in users_data:
    if u['name'].lower() == target_name.lower():
        boris_user = u
        break
analyze_user(boris_user, boris_workouts)