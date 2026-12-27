class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = list(reversed(sorted(zip(position,speed))))
        print (cars)
 
        fleet = []

        for pos,spd in cars:
            fleet.append((target - pos)/spd)
            if len(fleet)>=2 and fleet[-1] <= fleet[-2]:
                fleet.pop()
        #print(fleet)
        return len(fleet)
        
        