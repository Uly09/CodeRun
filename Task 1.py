import sys

def main():
    raw = input()
    strings = [s for s in raw.split(" ")]
    numbers = [int(s.strip()) for s in strings]
    sort_numbers = sorted(numbers)
    median = sort_numbers[1]
    
    print(median)
    pass


if __name__ == '__main__':
    main()