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
        print("Ошибка: файл users.xml не найден.")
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
        print("Ошибка: файл workouts.xml не найден.")
    return workouts
def get_stats(users, workouts):
    total_workouts = len(workouts)
    total_users = len(users)
    total_calories = 0
    total_minutes = 0
    total_distance = 0.0
    for w in workouts:
        total_calories = total_calories + w['calories']
        total_minutes = total_minutes + w['duration']
        total_distance = total_distance + w['distance']
    total_hours = total_minutes / 60
    print("ОБЩАЯ СТАТИСТИКА")
    print("===========================")
    print("Всего тренировок:", total_workouts)
    print("Всего пользователей:", total_users)
    print("Сожжено калорий:", total_calories)
    print(f"Общее время: {total_hours:.1f} часов")
    print(f"Пройдено дистанции: {total_distance:.1f} км")
    
users_data = load_users_data()
workouts_data = load_workouts_data()
get_stats(users_data, workouts_data)