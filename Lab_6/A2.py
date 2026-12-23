import xml.etree.ElementTree as ET
def load_users_data():
    try:
        users_tree = ET.parse('users.xml')
        users = []
        for user_elem in users_tree.getroot().findall('user'):
            user = {
                'user_id': int(user_elem.find('user_id').text),
                'name': user_elem.find('name').text,
                'age': int(user_elem.find('age').text),
                'weight': int(user_elem.find('weight').text),
                'fitness_level': user_elem.find('fitness_level').text,
                'workouts': []
            }
            users.append(user)
        return users
    except FileNotFoundError:
        print("Файл не найден")
        return []
def load_workouts_data():
    try:
        workouts_tree = ET.parse('workouts.xml')
        workouts = []
        for workout_elem in workouts_tree.getroot().findall('workout'):
            workout = {
                'workout_id': int(workout_elem.find('workout_id').text),
                'user_id': int(workout_elem.find('user_id').text),
                'date': workout_elem.find('date').text,
                'type': workout_elem.find('type').text,
                'duration': int(workout_elem.find('duration').text),
                'distance': float(workout_elem.find('distance').text),
                'calories': int(workout_elem.find('calories').text),
                'avg_heart_rate': int(workout_elem.find('avg_heart_rate').text),
                'intensity': workout_elem.find('intensity').text
            }
            workouts.append(workout)
        return workouts
    except FileNotFoundError:
        print("Файл не найден")
        return []
def analyze_user_activity(users):
    activity_list = []
    for user in users:
        u_workouts = user['workouts']
        count = len(u_workouts)
        calories = sum(w['calories'] for w in u_workouts)
        hours = sum(w['duration'] for w in u_workouts) / 60
        activity_list.append({
            'name': user['name'],
            'fitness_level': user['fitness_level'],
            'count': count,
            'calories': calories,
            'hours': hours
        })
    activity_list.sort(key=lambda item: item['count'], reverse=True)
    print("ТОП-3 АКТИВНЫХ ПОЛЬЗОВАТЕЛЕЙ:")
    for i in range(min(3, len(activity_list))):
        u = activity_list[i]
        print(f" {i + 1}. {u['name']} ({u['fitness_level']}):")
        print("    Тренировок:", u['count'])
        print("    Калорий:", u['calories'])
        print(f"    Время: {u['hours']:.1f} часов")
    print()
def analyze_workout_types(workouts):
    total_workouts = len(workouts)
    if total_workouts == 0:
        return
    types_dict = {}
    for workout in workouts:
        w_type = workout['type']
        if w_type not in types_dict:
            types_dict[w_type] = []
        types_dict[w_type].append(workout)
    print("РАСПРЕДЕЛЕНИЕ ПО ТИПАМ ТРЕНИРОВОК:")
    for w_type, w_list in types_dict.items():
        count = len(w_list)
        percent = (count / total_workouts) * 100
        avg_duration = round(sum(w['duration'] for w in w_list) / count)
        avg_calories = round(sum(w['calories'] for w in w_list) / count)
        print(f" {w_type.capitalize()}: {count} тренировок ({percent:.1f}%)")
        print(f"    Средняя длительность: {avg_duration} мин")
        print(f"    Средние калории: {avg_calories} ккал")
    print()
def find_user_workouts(users, user_name):
    user = next((u for u in users if u['name'].lower() == user_name.lower()), None)
    if user is not None:
        return user['workouts']
    return []
def analyze_user(user, workouts):
    if user is None:
        print("Пользователь не найден")
        return
    count = len(workouts)
    total_calories = sum(w['calories'] for w in workouts)
    total_hours = sum(w['duration'] for w in workouts) / 60
    total_distance = sum(w['distance'] for w in workouts)
    avg_calories = round(total_calories / count) if count > 0 else 0
    type_counts = {}
    for w in workouts:
        t = w['type']
        type_counts[t] = type_counts.get(t, 0) + 1
    fav_type = max(type_counts, key=type_counts.get) if type_counts else "нет"
    print(f"ДЕТАЛЬНЫЙ АНАЛИЗ ДЛЯ ПОЛЬЗОВАТЕЛЯ: {user['name']}")
    print("==========================================")
    print(f"Возраст: {user['age']} лет, Вес: {user['weight']} кг")
    print(f"Уровень: {user['fitness_level']}")
    print(f"Тренировок: {count}")
    print(f"Сожжено калорий: {total_calories}")
    print(f"Общее время: {total_hours:.1f} часов")
    print(f"Пройдено дистанции: {total_distance:.1f} км")
    print(f"Средние калории за тренировку: {avg_calories}")
    print(f"Любимый тип тренировки: {fav_type}")
    print()

users = load_users_data()
workouts = load_workouts_data()
for user in users:
    user['workouts'] = [w for w in workouts if w['user_id'] == user['user_id']]
analyze_user_activity(users)
analyze_workout_types(workouts)
user_name = "Борис"
user_workouts = find_user_workouts(users, user_name)
user_obj = next((u for u in users if u['name'].lower() == user_name.lower()), None)
analyze_user(user_obj, user_workouts)