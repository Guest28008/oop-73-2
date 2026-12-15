from faker import Faker

fake = Faker("ru_RU")    #"ru_RU" — данные на русском языке

print("=== Faker: случайные пользователи ===")
for i in range(1, 4):
    print(f"Пользователь {i}:")
    print("  Имя:   ", fake.name())
    print("  Email: ", fake.email())
    print("  Город: ", fake.city())
    print("  Телефон:", fake.phone_number())

print()


#Алгоритм

def two_sum(nums, target):
    # i — индекс первого числа
    for i in range(len(nums)):
        # j начинается с i + 1, чтобы не брать одно и то же число дважды
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                return [i, j]    # пара найдена — сразу возвращаем индексы
    return []                    # если пары нет — пустой список


#Сложность: O(n²),потому что цикл внутри цикла

print("=== Two Sum ===")
nums = [2, 7, 11, 15]
target = 9
print("nums =", nums, "target =", target)
print("Результат:", two_sum(nums, target))

print("nums = [3, 2, 4] target = 6")
print("Результат:", two_sum([3, 2, 4], 6))

print("nums = [1, 2, 3] target = 100")
print("Результат:", two_sum([1, 2, 3], 100))
