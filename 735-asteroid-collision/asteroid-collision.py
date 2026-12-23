class Solution:
    def asteroidCollision(self, asteroids: list[int]) -> list[int]:
        s=[]
        for x in asteroids:
            alive=True
            while s and s[-1]>0 and x<0:
                top=s[-1]
                if top==abs(x):
                    s.pop()
                    alive=False
                    break
                elif top<abs(x):
                    s.pop()
                else:
                    alive=False
                    break
            if alive:
                s.append(x)
        return s