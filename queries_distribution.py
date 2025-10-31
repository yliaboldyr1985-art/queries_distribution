def queries_distribution(search_queries):
    """ Словарь для хранения количества запросов по количеству слов"""
    word_count = {}
    
    for query in search_queries:
        # Разбиваем запрос на слова
        words = len(query.split())
        
        # Применяем счетчик слов
        if words in word_count:
            word_count[words] += 1
        else:
            word_count[words] = 1
    
    # Общее количество запросов
    total_queries = len(search_queries)
    
    # Создаем список для хранения результатов в процентах
    result = {}
    
    # Для каждого количества слов вычисляем процент
    for words, count in word_count.items():
        result[words] = (count / total_queries) * 100
    
    return result

# Используем список и получаем результат
search_queries = [
    "watch new movies", "coffee near me", "how to find the determinant", 
    "python", "data science jobs in UK", "courses for data science", 
    "taxi", "google", "yandex", "bing", "foreign exchange rates USD/BYN", 
    "Netflix movies watch online free", "Statistics courses online from top universities"
]

distribution = queries_distribution(search_queries)

for words, percentage in sorted(distribution.items()):
    print(f"{words} слова: {percentage:.2f}%")

    
input("Print Enter to exit")
