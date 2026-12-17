pattern = "roygbv"

with open("input.txt", 'r') as f:
    program = f.readline()

patternToDigit = {
    'r':1,
    'o':2,
    'y':3,
    'g':4,
    'b':5,
    'v':6,
}

def day2():
    current = 'r'
    ans = 0
    for i in range(len(program)):
        if patternToDigit[program[i]] <= patternToDigit[current]:
            ans += (patternToDigit[program[i]] + len(pattern)) - patternToDigit[current]
            current = program[i]
        else:
            ans += patternToDigit[program[i]] - patternToDigit[current]
            current = program[i]
    return print(ans)


day2()

countPattern = {
    'r': 0,
    'o': 0,
    'y': 0,
    'g': 0,
    'b': 0,
    'v': 0,
}

def day2_2():
    current = 'r'
    ans = 0
    for i in range(len(program)):
        countPattern[program[i]] += 1

    print(countPattern)

    for i in range(len(pattern)):
        ans += countPattern[pattern[i]] * 6
    print(ans - (len(pattern) - 1))


day2_2()
