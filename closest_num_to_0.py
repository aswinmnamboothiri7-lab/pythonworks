class ClosestNumber:
    def solution(self,arr):
        closesest=arr[0]
        for num in arr:
            if abs(num)< abs(closesest):
                closesest=num
            if closesest<0 and abs(closesest) in arr:
                print(abs(closesest))
            else:
                print(closesest)
cls=ClosestNumber()
cls.solution 

