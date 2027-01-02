# Big number rule (greedy) - "이것이 취업을 위한 코딩 테스트다" ch. 3


# n m k로 입력이 들어오고, m 이 될 때 동안, k번은 가장 큰 숫자를 적고, 
# 그 다음은 그 다음으로 큰 숫자로 하나를 채워서, 다음 k번까지 가장 큰 숫자를 다시 넣으면 됨

first_line = input("n m k를 입력하세요: ").split()
second_line = input("숫자 배열을 입력하세요: ")

n = int(first_line[0])
m = int(first_line[1])
k = int(first_line[2])
num_array = sorted(list(map(lambda a: int(a), second_line.split())), reverse=True)


print((m // (k+1)) * num_array[1] + (m- (m // (k+1))) * num_array[0])

    
