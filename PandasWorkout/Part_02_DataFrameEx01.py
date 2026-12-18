import pandas as pd

df = pd.DataFrame([[10, 20, 30, 40],
 [50, 60, 70, 80],
 [90, 100, 110, 120]],
 index=list('xyz'),
 columns=list('abcd'))

# print(df)
#print(df['a'])
#print(df[['a', 'b']])

#print(df.loc['x'])
#print(df.iloc[0])

# print(df.iloc[0]) # получение среза по сттрокам
# print(df.loc['x':'y']) # получение среза по сттрокам


df1 = pd.DataFrame([{'product_id':23, 'name':'computer', 'wholesale_price': 500,
 'retail_price':1000, 'sales':100},
 {'product_id':96, 'name':'Python Workout', 'wholesale_price': 35,
 'retail_price':75, 'sales':1000},
 {'product_id':97, 'name':'Pandas Workout', 'wholesale_price': 35,
 'retail_price':75, 'sales':500},
 {'product_id':15, 'name':'banana', 'wholesale_price': 0.5,
 'retail_price':1, 'sales':200},
 {'product_id':87, 'name':'sandwich', 'wholesale_price': 3,
 'retail_price':5, 'sales':300},
 ])

print(df1)

# 1. Для каких товаров розничная цена более чем вдвое превосходит оптовую?

print(df1['name'][df1['retail_price'] * 0.5 > df1['wholesale_price']])

# 2. Сравните доход компании от продажи продуктов, компьютеров и книг. Вы
# можете ориентироваться просто на индексы, не нужно выдумывать ничего
# сложного.

# Компьютеры
print(((df1['retail_price'] - df1['wholesale_price']) * df1['sales'])[0].sum())

# Книги
print(((df1['retail_price'] - df1['wholesale_price']) * df1['sales'])[[1,2]].sum())

# Продукты
print(((df1['retail_price'] - df1['wholesale_price']) * df1['sales'])[[3,4]].sum())


# 3. Ваша компания неплохо зарабатывает, так что вы можете себе позволить
# дать 30-процентную скидку на все оптовые цены. Рассчитайте новый чистый доход после этого изменения.

print(((df1['retail_price'] - df1['wholesale_price'] * 0.7) * df1['sales']).sum())