from datetime import date

def ten_to_two(x):
    s = ''
    while x > 0:
        s = str(x % 2) + s
        x = x // 2
    return int(s)

def polindrom(x):
    if str(x)==str(x)[::-1]:
        return True

def reverse(x):
    return x[::-1]

def even_or_odd(x):
   if x % 2 == 0: return 'even'
   if x % 2 != 0: return 'odd'

def days_until_newyear(y,m,d):
    return (date(y+1,1,1) - date(y,m,d)).days
