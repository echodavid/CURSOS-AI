# EXERCISE 1
def round_to_two_places(num):
    """Return the given number rounded to two decimal places. 
    
    >>> round_to_two_places(3.14159)
    3.14
    """

    rounded_num = round(num, 2)
    return rounded_num

# Check your answer
print(round_to_two_places(3.14159))


# EXERCISE 2
print(round(1200,-3))
# Can you think of a case where this would be useful?  Once you're ready, run the code cell below to see the answer and to receive credit for completing the problem.


# EXERCISE 3
# Modify it so that it optionally takes a second argument representing the number of friends the candies are being split between. If no second argument is provided, it should assume 3 friends, as before.

def to_smash(total_candies, num_friends=3):
    """Return the number of leftover candies that must be smashed after distributing
    the given number of candies evenly between the specified number of friends.


    >>> to_smash(91)
    1
    """

    return total_candies % num_friends

# Check your answer
print(to_smash(91))
print(to_smash(91, 4))


# EXERCISE 4
round_to_two_places(9.9999)

x = -10
y = 5
# Which of the two variables above has the smallest absolute value?
smallest_abs = min(abs(x), abs(y))
def f(x):
    y = abs(x)
    return y

print(f(5))
