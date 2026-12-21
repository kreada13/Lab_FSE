import xml.etree.ElementTree as ET
import matplotlib.pyplot as plt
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
def plot_charts(users, workouts):
    if len(workouts) == 0 or len(users) == 0:
        print("Нет данных для построения графиков.")
        return
    #График 1
    type_counts = {}
    for w in workouts:
        t = w['type']
        if t not in type_counts:
            type_counts[t] = 0
        type_counts[t] = type_counts[t] + 1
    labels_1 = list(type_counts.keys())
    values_1 = list(type_counts.values())
    plt.figure(figsize=(8, 6))
    plt.pie(values_1, labels=labels_1, autopct='%1.1f%%', startangle=90)
    plt.title("Распределение типов тренировок")
    plt.show()
    #График 2
    user_activity = []
    for u in users:
        user_activity.append([u['name'], len(u['workouts'])])
    n = len(user_activity)
    for i in range(n):
        for j in range(0, n - i - 1):
            if user_activity[j][1] < user_activity[j + 1][1]:
                temp = user_activity[j]
                user_activity[j] = user_activity[j + 1]
                user_activity[j + 1] = temp
    names_2 = []
    counts_2 = []
    for item in user_activity:
        names_2.append(item[0])
        counts_2.append(item[1])
    plt.figure(figsize=(10, 6))
    bars2 = plt.bar(names_2, counts_2, color='skyblue')
    plt.title("Активность пользователей (количество тренировок)")
    plt.xlabel("Пользователи")
    plt.ylabel("Количество тренировок")
    plt.xticks(rotation=45)
    for bar in bars2:
        yval = bar.get_height()
        plt.text(bar.get_x() + bar.get_width() / 2, yval + 0.1, int(yval), ha='center', va='bottom')
    plt.tight_layout()
    plt.show()
    #График 3
    eff_data = {}
    for w in workouts:
        t = w['type']
        if t not in eff_data:
            eff_data[t] = {'cal': 0, 'min': 0}
        eff_data[t]['cal'] = eff_data[t]['cal'] + w['calories']
        eff_data[t]['min'] = eff_data[t]['min'] + w['duration']
    eff_list = []
    for t, d in eff_data.items():
        efficiency = d['cal'] / d['min']
        eff_list.append([t, efficiency])
    n = len(eff_list)
    for i in range(n):
        for j in range(0, n - i - 1):
            if eff_list[j][1] < eff_list[j + 1][1]:
                temp = eff_list[j]
                eff_list[j] = eff_list[j + 1]
                eff_list[j + 1] = temp
    types_3 = []
    vals_3 = []
    for item in eff_list:
        types_3.append(item[0])
        vals_3.append(item[1])
    plt.figure(figsize=(9, 6))
    bars3 = plt.bar(types_3, vals_3, color='mediumorchid')
    plt.title("Эффективность тренировок (калории/минуту)")
    plt.xlabel("Тип тренировки")
    plt.ylabel("Калории в минуту")
    plt.xticks(rotation=45)
    for bar in bars3:
        yval = bar.get_height()
        plt.text(bar.get_x() + bar.get_width() / 2, yval + 0.1, f"{yval:.2f}", ha='center', va='bottom')
    plt.tight_layout()
    plt.show()
    #График 4
    cal_list = []
    for u in users:
        total_c = 0
        for w in u['workouts']:
            total_c = total_c + w['calories']
        cal_list.append([u['name'], total_c, u['fitness_level']])
    n = len(cal_list)
    for i in range(n):
        for j in range(0, n - i - 1):
            if cal_list[j][1] < cal_list[j + 1][1]:
                temp = cal_list[j]
                cal_list[j] = cal_list[j + 1]
                cal_list[j + 1] = temp
    names_4 = []
    vals_4 = []
    colors_4 = []
    for item in cal_list:
        names_4.append(item[0])
        vals_4.append(item[1])
        lvl = item[2]
        if lvl == 'продвинутый':
            colors_4.append('red')
        elif lvl == 'средний':
            colors_4.append('orange')
        else:
            colors_4.append('green')
    plt.figure(figsize=(10, 6))
    bars4 = plt.bar(names_4, vals_4, color=colors_4)
    plt.title("Сравнение пользователей по общим затраченным калориям")
    plt.xlabel("Пользователи")
    plt.ylabel("Общие калории")
    plt.xticks(rotation=45)
    for bar in bars4:
        yval = bar.get_height()
        plt.text(bar.get_x() + bar.get_width() / 2, yval + 30, int(yval), ha='center', va='bottom')
    legend_handles = [
        plt.Rectangle((0, 0), 1, 1, color='red', label='Продвинутый'),
        plt.Rectangle((0, 0), 1, 1, color='orange', label='Средний'),
        plt.Rectangle((0, 0), 1, 1, color='green', label='Начальный')
    ]
    plt.legend(handles=legend_handles)
    plt.tight_layout()
    plt.show()

users_data = load_users_data()
workouts_data = load_workouts_data()
attach_workouts_to_users(users_data, workouts_data)
plot_charts(users_data, workouts_data)