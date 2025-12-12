import random

COLORS = ['R', 'G', 'B', 'Y', 'W', 'O']
TRIES = 10
CODE_LENGTH = 4

def generate_code():
    code = []

    for _ in range(CODE_LENGTH):
        color = random.choice(COLORS)
        code.append(color)

    return code

def guess_code():

    while True:
        guess = input('guess: ').upper().split(",")

        if len(guess) != CODE_LENGTH:
            print(f'you must enter {CODE_LENGTH} colors')
            continue

        for color in guess:
            if color not in COLORS:
                print(f'invalid color {color} tryagain.')
                break
        else:
            break
    
    return guess

def check_code(guess, real_code):
    color_count = {}
    correct_pos = 0
    incorrect_pos = 0
    invalid_color = set()

    for color in real_code:
        if color not in color_count:
            color_count[color] = 0
        color_count[color] += 1

    for guess_color, real_color in zip(guess, real_code):
        if guess_color == real_color:
            correct_pos += 1
            color_count[guess_color] -= 1
    
    for guess_color, real_color in zip(guess, real_code):
        if guess_color in color_count and color_count[guess_color] > 0:
            incorrect_pos += 1
            color_count[guess_color] -= 1
        if guess_color not in color_count:
            invalid_color.add(guess_color)

    return correct_pos, incorrect_pos, invalid_color

def game():
    print('the valid colors are ',*COLORS)
    code = generate_code()
    for attempts in range(1, TRIES + 1):
        guess = guess_code()
        correct_pos, incorrect_pos, invalid = check_code(guess, code)
        

        if correct_pos == CODE_LENGTH:
            print(f'you get the code with {attempts} tries')
            break

        print(f'correct_position = {correct_pos}, incorrect_position = {incorrect_pos}, this color is not in list', *invalid)
    else:
        print('you are out of tries the code is', *code)

if __name__ == "__main__":
    game()