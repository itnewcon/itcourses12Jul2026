days = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday","Sunday")
# days[0] = "Sunday"   # error: : TypeError: 'tuple' object does not support item assignment

#if you really wish to change tuple values then 
#convert it to list first using list()
# Example:
newday = list(days)
newday[0] = "Sunday"

days = tuple(newday)

print(days)