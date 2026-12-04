class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        

        for i in range(len(arr)-1):
            
            r_max=max(arr[i+1:])
            arr[i]=r_max 
        arr[-1]=-1
        return arr 


        