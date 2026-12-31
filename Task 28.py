import sys

N = 7
sequence = [1, 4, 2, 3, 10, 5, 6]  
max = max(sequence)
list_of_subsequences = []

# понять, почему добавляет в массив лишние элементы

def find_LIS (seq: list[int], min: int, subseq: list[int]):
    global max, list_of_subsequences

    for i in range(len(seq)):
        if seq[i] > min and seq[i] < max:
            if any(min < item < seq[i] for item in seq):
                list_of_subsequences.append(find_LIS(seq[i + 1:], min, subseq))

            min = seq[i]
            subseq.append(seq[i])

        elif seq[i] == max:
            tail = find_LIS(seq[i + 1:], min, subseq)

            if len(tail) != 0:
                subseq.append(max)
                list_of_subsequences.append(subseq)

                return tail
            
            else:
                subseq.append(max)
                return subseq

    return subseq

result = find_LIS(sequence, -10001, [])
list_of_subsequences.append(result)
print(list_of_subsequences)

# правильный ответ [1, 2, 3, 5, 6]