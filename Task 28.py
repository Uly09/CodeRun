import sys

N = 7
seq = [1, 4, 2, 3, 10, 5, 6]
min = -10001
subseq = []

for i in range(N):
    if seq[i] > min and seq[i] < max(seq):
        min = seq[i]
        subseq.append(seq[i])

    elif seq[i] == max(seq):
        tail = []

        for j in range(i + 1, N):
            if seq[j] > min and seq[j] < max(seq):
                tail.append(seq[j])
                min = seq[j]

        if len(subseq) + 1 < len(subseq) + len(tail):
            subseq = subseq + tail
            break
        else:
            subseq.append(max(seq))
            break

print(subseq)

# правильный ответ [1, 2, 3, 5, 6]