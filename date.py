a,b,c = map(int,input().split('/'))
dates = set()

def date_problem(a,b,c):
    def is_leap(y):
        if (y%4==0 and y%100!=0) or (y%400==0):
            return True
        else :
            return False
    def is_valid(y,m,d):
        if m<1 or m>12 or d<1:
            return False
        m_days=[31, 29 if is_leap(y) else 28,31,30,31,30,31,31,30,31,30,31]
        return d<=m_days[m-1]
    def get_year(yy):
        if 60 <= yy <= 99:
            return yy+1900
        else :
            return yy+2000
##  a年/b月/c日
    year = get_year(a)
    if is_valid(year,b,c):
        dates.add((year,b,c))
##  c年/b月/a日
    year = get_year(c)
    if is_valid(year,b,a):
        dates.add((year,b,a))
##   c年/a月/b日
    year = get_year(c)
    if is_valid(year,a,b):
        dates.add((year,a,b))
date_problem(a,b,c)
for year,month,day in sorted(dates):
    print(f"{year:04d}-{month:02d}-{day:02d}")
