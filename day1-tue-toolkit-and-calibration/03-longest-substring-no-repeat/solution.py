
def solution(s: str) -> int:
    l = 0
    r = 0
    total = 0
    maxres = 0
    seen = set()
    while (r < len(s)):
        while (s[r] in seen):
            total -= 1
            seen.remove(s[l])
            l+= 1
        seen.add(s[r])
        r += 1
        total += 1
        maxres = max(total,maxres)
    return maxres
        
            