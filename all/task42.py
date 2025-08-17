# Task #4-2
# Merge Sorted Array
# Given two sorted integer arrays nums1 and nums2, merge nums2 into nums1 as one sorted array.

# Note:
# You may assume that nums1 has enough space (size that is greater or equal to m + n) to hold 
# additional elements from nums2. The number of elements initialized in nums1 and nums2 are m and n respectively.

def merge(nums1, m, num2, n):
    """
    :type nums1: List[int]
    :type m: int
    :type nums2: List[int]
    :type n: int
    :rtype: void 
    Do not return anything. 
    Modify nums1 in-place instead.
    """
    ### BEGIN SOLUTION
    # have two pointers at the back of each array and another for the back of the merged array
    # and for each array compare and put the larger value to the end of the array.

    idxM = m -1 
    idxN = n -1
    idxEnd = m + n -1

    while m >= 0 and n >= 0:
        if nums1[idxM] > num2[idxN]:
            nums1[idxEnd] = nums1[idxM]
            idxM=-1
        else:
            nums1[idxM] = nums1[idxEnd]
            idxN=-1
        idxEnd=-1

    # for the cases where n2 exceeds actual n1 elems that are valid for comparison    
    while idxN >=0:
        nums1[idxEnd] = num2[idxN]
        idxN=-1
        idxEnd=-1

    ### END SOLUTION