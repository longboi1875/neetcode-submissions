class Solution:
    # returns the number of ways to climb stairs
    cache = {}

    def climbStairs(self, n: int) -> int:
        # return the number of distinct ways to climb a staircase

        # return the number of different ways you can sum 1 and 2 = n

        # a(1) + b(2) = n

        # can be solved recursively, or with dynamic programming
        # rcursion is simple case, just summing steps of 1 or 2, but this is 2^n, as recursion. Worst case time complexity possible

        # array cache to store results of recursion and avoid repeated work


        if (n == 1):
            return 1;
        elif (n == 2): 
            return 2;
        else:
            if n in self.cache:
                return self.cache[n]
            
            first = self.climbStairs(n - 1)
            second = self.climbStairs(n - 2)

            self.cache[n - 1] = first
            self.cache[n - 2] = second
            

            return first + second;




