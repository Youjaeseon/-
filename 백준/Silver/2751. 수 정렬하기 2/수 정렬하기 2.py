import sys
input = sys.stdin.readline

N = int(input())
st = []

for i in range(N):
    a = int(input())
    st.append(a)

st.sort()

for i in st:
    print(i)