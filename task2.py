import heapq

def merge_k_lists(lists):
    min_heap = []
    
    # 1. Ініціалізація: додаємо перший елемент з кожного списку в купу.
    # Ми зберігаємо кортеж: (значення, індекс_списку, індекс_елемента_в_списку)
    for i, lst in enumerate(lists):
        if lst:  # Перевіряємо, чи список не порожній
            # lst[0] - саме значення
            # i - індекс списку (щоб знати, з якого списку брати наступний)
            # 0 - індекс елемента в цьому списку
            heapq.heappush(min_heap, (lst[0], i, 0))
            
    merged_list = []
    
    # 2. Основний цикл
    while min_heap:
        # Витягуємо найменший елемент
        val, list_idx, element_idx = heapq.heappop(min_heap)
        
        # Додаємо значення до результату
        merged_list.append(val)
        
        # 3. Додаємо наступний елемент з того ж списку, якщо він існує
        if element_idx + 1 < len(lists[list_idx]):
            next_val = lists[list_idx][element_idx + 1]
            # Додаємо в купу: нове значення, той самий список, наступний індекс
            heapq.heappush(min_heap, (next_val, list_idx, element_idx + 1))
            
    return merged_list

# --- Тестування ---
lists = [[1, 4, 5], [1, 3, 4], [2, 6]]
merged_list = merge_k_lists(lists)

print("Вхідні списки:", lists)
print("Відсортований список:", merged_list)