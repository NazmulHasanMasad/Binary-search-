class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        A,B=nums1, nums2
        total= len(A)+len(B)
        half=total//2

        if len(A)>len(B):
            A,B =B,A
        
        l=0 ,r=len(A)-1
        while True:
            i=(l+r)//2
            j=half-i-2

        Aleft=A[i] if i >=0 else float("-infinity")
        Aright=A[i+1] if i+1 < len(A) else float("infinity")
        Bleft=B[j] if j >=0 else float("-infinity")
        Bright=B[j+1] if j < len(B) else float("infinity")


        

        