# 답 = (앞 K글자 트라이의 노드 수) + (뒤 K글자를 뒤집은 트라이의 노드 수)
#
# 메모리 128MB에서 파이썬 dict 트라이(노드 최대 200만 개)는 초과하므로
# 트라이를 직접 만들지 않고 "정렬 + 인접 LCP"로 노드 수를 셉니다.
# 정렬된 문자열을 순서대로 트라이에 넣으면, 각 문자열이 새로 만드는 노드 수는
# (길이 - 바로 앞 문자열과의 공통 접두사 길이)와 정확히 같습니다.
import sys


def trie_size(strs):
    strs = sorted(set(strs))
    total = 0
    prev = b""
    for s in strs:
        lcp = 0
        for a, b in zip(prev, s):
            if a != b:
                break
            lcp += 1
        total += len(s) - lcp
        prev = s
    return total


def main():
    data = sys.stdin.buffer.read().split()
    n, k = int(data[0]), int(data[1])
    words = data[2:2 + n]

    front = [w[:k] for w in words]
    back = [w[k:][::-1] for w in words]  # 뒤집어서 넣어야 끝부분이 공유됨
    print(trie_size(front) + trie_size(back))


main()