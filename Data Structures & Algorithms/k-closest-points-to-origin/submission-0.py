class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        j=[]
        for i in points:
            dist = math.sqrt((i[0] - 0)**2 + (i[1] - 0)**2)
            j.append(dist)
        
        # zip and sort with lambda
        return [k[0] for k in sorted(zip(points,j), key=lambda x: x[1])][:k]
        
        