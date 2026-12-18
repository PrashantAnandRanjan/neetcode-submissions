class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        p = {}
        for x in strs:
            az = {"a":0, "b":0, "c":0, "d":0, "e":0, "f":0, "g":0, "h":0, "i":0, "j":0, "k":0, "l":0, "m":0, "n":0, "o":0, "p":0, "q":0, "r":0, "s":0, "t":0, "u":0, "v":0, "w":0, "x":0, "y":0, "z":0}
            d = {}
            l = list(x)
            for y in set(l):
                # print(y, l.count(y))
                d[y] = l.count(y)
            d = {**az, **d}
            t = list(d.values())
            c = ".".join(str(i) for i in t)

            if c in p:
                p[c].append(x)
            else:
                p[c] = [x]
        # print(list(p.values()))
        return list(p.values())