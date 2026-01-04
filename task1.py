import heapq

def min_cost_to_connect_cables(cables):
    # Якщо кабелів менше двох, витрати на з'єднання = 0 (або нічого з'єднувати)
    if len(cables) <= 1:
        return 0
    
    # 1. Створюємо купу зі списку (перетворюємо список на купу in-place)
    heapq.heapify(cables)
    
    total_cost = 0
    
    # 2. Поки в купі більше одного кабелю
    while len(cables) > 1:
        # Дістаємо два найменші кабелі
        first_smallest = heapq.heappop(cables)
        second_smallest = heapq.heappop(cables)
        
        # Рахуємо витрати на їх з'єднання
        current_connection_cost = first_smallest + second_smallest
        
        # Додаємо до загальних витрат
        total_cost += current_connection_cost
        
        # Кладемо новий з'єднаний кабель назад у купу
        heapq.heappush(cables, current_connection_cost)
        
    return total_cost

# --- Тестування ---
cables = [4, 3, 2, 6]
# Порядок об'єднання буде: 
# 1. (2 + 3) = 5. Витрати: 5. Купа: [4, 5, 6]
# 2. (4 + 5) = 9. Витрати: 5 + 9 = 14. Купа: [6, 9]
# 3. (6 + 9) = 15. Витрати: 14 + 15 = 29. Купа: [15]
# Результат: 29

print(f"Кабелі: {cables}")
# Зверніть увагу: heapify змінює список на місці, тому для тесту передаємо копію або відновлюємо список
print(f"Мінімальні витрати: {min_cost_to_connect_cables([4, 3, 2, 6])}")