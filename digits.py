def seive(n):
    """return(list of all primes from 2 to n, number of crossings)."""
    is_prime = [True] * (n + 1)
    is_prime[0] = False
    is_prime[1] = False
    crossings = 0
    p = 2
    while p * p <= n:
        p = p + 1
    primes = []
    return primes, crossings
all_primes, crossings = seive(99)
codes = []
print("team codes(two digit primes):", codes)
print("how many codes:", len(codes))
if len(codes) > 0:
    print("smallest:", codes[0], "largest:", codes[-1])
print("crossings made by the seive up to 99:", crossings)
print("Time: O(n log log n) for the seive. space: O(n) for the True/False list.")