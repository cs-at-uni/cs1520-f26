# Announcements:
# * 2 weeks left -- we'll cover randomized algorithms this week,
#   and use next week for review/office hours/questions
# * Our final exam time is 0800 on Monday, December 14
#   * no exam, but you can use it for questions, makeups, etc.
# * Officially, things are due December 11th
#   * I will grade anything I receive by December 22, 11:59pm
# * The syllabus has us doing 5(?) programming projects for 20% of your grade
#   * The single assignment can be worth 20% if you'd like, or ...
#     ... it can be worth 5% and labs will be worth 35%
# * This Tuesday, December 1, Nathan will be in the lab to help with HW
#   * same plan for Tuesday, December 8
# * Our last quiz will be next Monday, December 7
#   * Friday we'll review anything that might be asked
from random import randint

###############################################################################
# Today's topic: how we can find really large prime numbers
# * e.g. find a 10 digit prime number
#   * I would start with 1000000001, check if it's prime, if not, increment by 2
#     and check for primality again, and repeat
def find_big_prime(starting_number):
    found_prime = False

    if starting_number % 2 == 0:
        starting_number += 1
    
    while(not found_prime):
        found_prime = is_prime(starting_number)
        if not found_prime:
            starting_number += 2

    return starting_number


def is_prime(number):
    divisor = 3
    while divisor <= (number ** 0.5 + 1):
        if number % divisor == 0:
            return False
        divisor += 1

    return True


def is_probably_prime_basic(number):
    check_count = number ** 0.5 / 2

    while check_count > 0:
        check_count -= 1

        if number % randint(3, int(number ** 0.5 + 1)) == 0:
            return False

    return True


def exponentiation_by_squaring_with_modulo(base, exponent, mod):
    result = 1

    while exponent > 1:
        if exponent % 2 == 1:
            result = (base * result) % mod
            exponent = exponent - 1
        base = (base * base) % mod
        exponent = exponent // 2

    return (result * base) % mod


def is_probably_prime(number):
    # If 'number' is composite, I have a 0.5 chance of labeling it
    # as such with one check (not true, but let's pretend it is for now)
    check_count = 10

    while check_count > 0:
        check_count -= 1
        base = randint(2, number - 1)

        #if (base ** (number -1)) % number != 1:
        if exponentiation_by_squaring_with_modulo(base,number - 1,number) != 1:
            return False

    return True


def main():
    #print(find_big_prime(1000000000000001))
    print('Actual next prime:')
    print('1000000000000037')

    starting_number = 1000000000000001

    while not is_probably_prime(starting_number):
        starting_number += 2
    
    print('Probable prime:')
    print(starting_number)

if __name__=='__main__':
    main()