# Check Whether Two Arrays Are Equal

# input: arr1 = [1, 2, 3, 2]
#        arr2 = [2, 1, 2, 3]

# output: True

# from collections import Counter
class Solution:
    def checkEquals(self, arr1 : list[int], arr2 : list[int]) -> bool:
        map1 ={}
        map2 = {}
        for num in arr1:
            map1[num] = map1.get(num, 0) + 1
        for num in arr2:
            map2[num] = map2.get(num,0) + 1
        # return Counter(arr1) == Counter(arr2)
        return map1 == map2


if __name__ == "__main__":
    sol = Solution()

    arr1 = [1, 2, 3, 2]
    arr2 = [2, 1, 2, 4]

    res = sol.checkEquals(arr1, arr2)

    print(res)