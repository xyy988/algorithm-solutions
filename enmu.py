def experssion_problem():
    from itertools import permutations
    count = 0
    for nums in permutations(range(1,10),9):
        a = nums[0]*100 + nums[1]*10 + nums[2]
        b = nums[3]*100 + nums[4]*10 + nums[5]
        c = nums[6]*100 + nums[7]*10 + nums[8]
        if a+b == c:
            count += 1
    return count
ans=experssion_problem()
print(ans)
def experssion_count_optimized():
    from itertools import permutations
    count = 0
    for a_digitals in permutations(range(1,10),9):
        a = a_digitals[0]*100 + a_digitals[1]*10 + a_digitals[2]
        remaining=[i for i in range(1,10) if i not in a_digitals]

        for b_digitals in permutations(range(1,10),9):
            b = b_digitals[0]*100 + b_digitals[1]*10 + b_digitals[2]
            c = a+b

        if 100<=c<=999:
            c_digitals = [c//100,(c//10)%10,c%10]
            all_digitals = set(a_digitals+b_digitals+tuple(c_digitals))

            if len(all_digitals)==9 and 0 not in c_digitals:
                count += 1
    return count
rel=experssion_count_optimized()
print(rel)
