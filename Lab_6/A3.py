import xml.etree.ElementTree as ET
import matplotlib.pyplot as plt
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
def plot_charts(users, workouts):
    if len(users) == 0 or len(workouts) == 0:
        print("Нет данных для построения диаграмм")
        return
    #Круговая диаграмма типов тренировок
    type_counts = {}
    for w in workouts:
        w_type = w['type']
        type_counts[w_type] = type_counts.get(w_type, 0) + 1
    labels_1 = list(type_counts.keys())
    values_1 = list(type_counts.values())
    plt.figure(figsize=(8, 6))
    plt.pie(values_1, labels=labels_1, autopct='%1.1f%%', startangle=90)
    plt.title("Распределение типов тренировок")
    plt.show()
    #Столбчатая диаграмма активности пользователей
    user_activity = []
    for u in users:
        user_activity.append((u['name'], len(u['workouts'])))
    user_activity.sort(key=lambda x: x[1], reverse=True)
    names_2 = [item[0] for item in user_activity]
    counts_2 = [item[1] for item in user_activity]
    plt.figure(figsize=(10, 6))
    plt.bar(names_2, counts_2, color='skyblue')
    plt.title("Активность пользователей (количество тренировок)")
    plt.xlabel("Пользователи")
    plt.ylabel("Количество тренировок")
    plt.xticks(rotation=45)
    for i in range(len(counts_2)):
        plt.text(i, counts_2[i] + 0.1, counts_2[i], ha='center')
    plt.tight_layout()
    plt.show()
    #Столбчатая диаграмма эффективности тренировок
    eff_list = []
    workout_types = set(w['type'] for w in workouts)
    for t in workout_types:
        t_workouts = [w for w in workouts if w['type'] == t]
        total_cal = sum(w['calories'] for w in t_workouts)
        total_min = sum(w['duration'] for w in t_workouts)
        eff_list.append((t, total_cal / total_min))
    eff_list.sort(key=lambda x: x[1], reverse=True)
    types_3 = [item[0] for item in eff_list]
    vals_3 = [item[1] for item in eff_list]
    plt.figure(figsize=(9, 6))
    plt.bar(types_3, vals_3, color='mediumorchid')
    plt.title("Эффективность тренировок (калории/минуту)")
    plt.xlabel("Тип тренировки")
    plt.ylabel("Калории в минуту")
    plt.xticks(rotation=45)
    for i in range(len(vals_3)):
        plt.text(i, vals_3[i] + 0.1, f"{vals_3[i]:.2f}", ha='center')
    plt.tight_layout()
    plt.show()
    #Cравнительная диаграмма пользователей
    cal_list = []
    for u in users:
        total_c = sum(w['calories'] for w in u['workouts'])
        cal_list.append((u['name'], total_c, u['fitness_level']))
    cal_list.sort(key=lambda x: x[1], reverse=True)
    names_4 = [item[0] for item in cal_list]
    vals_4 = [item[1] for item in cal_list]
    colors_4 = []
    for item in cal_list:
        if item[2] == 'продвинутый':
            colors_4.append('red')
        elif item[2] == 'средний':
            colors_4.append('orange')
        else:
            colors_4.append('green')
    plt.figure(figsize=(10, 6))
    plt.bar(names_4, vals_4, color=colors_4)
    plt.title("Сравнение пользователей по общим затраченным калориям")
    plt.xlabel("Пользователи")
    plt.ylabel("Общие калории")
    plt.xticks(rotation=45)
    for i in range(len(vals_4)):
        plt.text(i, vals_4[i] + 30, vals_4[i], ha='center')
    plt.bar([], [], color='red', label='Продвинутый')
    plt.bar([], [], color='orange', label='Средний')
    plt.bar([], [], color='green', label='Начальный')
    plt.legend()
    plt.tight_layout()
    plt.show()

users = load_users_data()
workouts = load_workouts_data()
for user in users:
    user['workouts'] = [w for w in workouts if w['user_id'] == user['user_id']]
plot_charts(users, workouts)