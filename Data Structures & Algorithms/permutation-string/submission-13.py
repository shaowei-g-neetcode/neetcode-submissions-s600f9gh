class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s2) < len(s1):
            return False
        needCount = [0] * 26
        haveCount = [0] * 26

        def newOrd(a):
            return ord(a) - ord('a')

        for i in range(len(s1)):
            needCount[newOrd(s1[i])] += 1
            haveCount[newOrd(s2[i])] += 1
        if needCount == haveCount:
            return True

        for r in range(len(s1), len(s2)):
            haveCount[newOrd(s2[r - len(s1)])] -= 1
            haveCount[newOrd(s2[r])] += 1
            if haveCount == needCount:
                return True
        return False
