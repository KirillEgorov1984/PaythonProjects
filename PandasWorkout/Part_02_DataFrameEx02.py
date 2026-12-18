import pandas as pd
import numpy as np

df = pd.DataFrame([{'product_id':23, 'name':'computer', 'wholesale_price': 500,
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

df['current_net'] = ((df['retail_price'] - df['wholesale_price'])
 * df['sales'])
df['after_15'] = df['current_net'] * 0.85
df['after_20'] = df['current_net'] * 0.80
df['after_25'] = df['current_net'] * 0.75
print(df[['current_net', 'after_15', 'after_20', 'after_25']].sum())


# 1. Альтернативный план налогообложения состоит в применении налоговой
# ставки 25 %, но только для тех товаров, по которым наш чистый доход превышает 20000. 
# Если применить этот план, как изменится благосостояние
# нашей компании?

# Проще всего реализовать это можно с помощью лямбды и встроенного if-else
print(df['current_net'].apply(lambda c: c*0.75 if c > 20000 else c).sum())

# Более длинный подход состоит в написании отдельной функции с обычным if-else
def calculate_tax(c):
 if c > 20000:
    return c * 0.75
 return c
print(df['current_net'].apply(calculate_tax).sum())

# 2. Еще один вариант плана налогообложения состоит в установке величины
# налога в 25 % на товары с розничной ценой, превышающей 80, 10 % – на
# товары с розничной ценой между 30 и 80 и освобождении от налога всех
# остальных товаров. Воспроизведите в нашем примере такой сценарий налогообложения.


# Воспользуемся функцией pd.cut и переведем категории в числа с плавающей точкой
df['after_tax'] = pd.cut(df['retail_price'],
 bins=[0, 30, 80, df['retail_price'].max()],
 labels=[1, 0.9, 0.75]).astype(np.float64)
df['final_net'] = df['current_net'] * df['after_tax']
df

print (df)


# 3. Все эти длинные числа с плавающей точкой очень трудно читать. Установите в pandas опцию float_format таким образом, чтобы числа с плавающей
# точкой отображались с запятыми, разделяющими разряды (три знака), точкой и лишь двумя десятичными знаками после нее. Это непростое задание,
# требующее понимания вызываемых объектов в Python и метода str.format.

pd.options.display.float_format = '{:,.2f}'.format
df
print (df)
