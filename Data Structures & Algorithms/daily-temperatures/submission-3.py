class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        maxStack = []
        n = len(temperatures)
        res = [0]*n
        maxar=[-math.inf]*n # record potential maximums
        # if temperature is just one val just return zero
        if n < 2:
            return [0]

        # start from penultimate and move backwards
        for i in range(n-2,-1,-1):
            curr = temperatures[i]
            j = i+1
            # move forwards till a bigger candidate or end
            while j < n:
                comp = temperatures[j]
                # if theres a bigger candidate
                # record it
                if curr < comp:
                    res[i] = j-i
                    maxar[i] = comp
                    break
                
                # if there is a negative answer there is no candidate so just break
                elif maxar[j] < 0:
                    res[i] = 0
                    break
                
                # if not check if candidate itself has bigger subcandidate
                # and take it if its valid
                elif curr < maxar[j]:
                    res[i] = j - i + res[j]
                    maxar[i] = maxar[j]
                    break
                
                # if not set j to be the wrong subcandidates idx and check again from there
                else:
                    j = j+res[j]
        return res
                    




            
            
        