# a = 18
# b = 16
#
# # ==, !=, >, <, >=, <=
# # Takes 2 things and returns True or False
#
# print(a > b)
#
# # Logical Operators
# # Not Operator [not] : Reverses the boolean
#
# rain = bool(input('Is it raining? Leave blank for False. Type anything for true: '))
#
# not_rain = not rain
#
# print(f'Is it not raining?: {not_rain}')
#
# # And operator [and] : Operate on 2 booleans
#
# # and operator Truth table
# #       a       b       a and b
# #       T       T       T
# #       T       F       F
# #       F       T       F
# #       F       F       F
# # Both must be True
# rain = True
# sunny = True
#
# rainbow = rain and sunny
# print(f'There is a rainbow: {rainbow}')
#
# # or operator [or] : Operates on 2 booleans
# #       a       b       a or b
# #       T       T       T
# #       T       F       T
# #       F       T       T
# #       F       F       F
# # Only 1 must be True
# good_grade = True
# over_18 = True
#
# discount = over_18 or good_grade
# print(f'There is a discount: {discount}')
#
# # not truth table
# #       a       not a
# #       T       F
# #       F       T


print()
print("CHALLENGE 2: WEATHER ADVISOR")
print("-" * 40)
print("Create a program that gives clothing advice based on weather conditions.")
print("Rules:")
print("  If temperature > 75 AND not raining: 'Wear shorts and a t-shirt!'")
print("  If temperature <= 32 OR snowing: 'Wear a heavy coat and boots!'")
print("  Otherwise: 'Dress comfortably!'")
print()

temperature = int(input("Enter temperature: "))
raining = bool(input("Enter raining: "))
snowing = bool(input("Enter snowing: "))
if temperature > 75 and not raining:
    print("Wear shorts and a t-shirt!")
else:
    if temperature <= 32 or snowing:
        print('Wear a heavy coat and boots!')
    else:
        print('Dress comfortably!')
