from math import gcd

class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:

        def lcm(x, y):
            return x * y // gcd(x, y)

        ab = lcm(a, b)
        bc = lcm(b, c)
        ac = lcm(a, c)
        abc = lcm(ab, c)

        left = 1
        right = n * min(a, b, c)

        while left < right:

            mid = (left + right) // 2

            count = (
                mid // a + mid // b + mid // c
                - mid // ab - mid // bc - mid // ac
                + mid // abc
            )

            if count < n:
                left = mid + 1
            else:
                right = mid

        return left
'''
Brute-force code
class Solution:
    def nthUglyNumber(self, n, a, b, c):
        count = 0
        num = 0

        while count < n:
            num += 1

            if num % a == 0 or num % b == 0 or num % c == 0:
                count += 1

        return num
'''
def main():
    n = int(input("Enter n: "))
    a = int(input("Enter a: "))
    b = int(input("Enter b: "))
    c = int(input("Enter c: "))

    obj = Solution()
    result = obj.nthUglyNumber(n, a, b, c)

    print("Nth ugly number:", result)


if __name__ == "__main__":
    main()
    