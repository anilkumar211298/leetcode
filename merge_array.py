class solution:
    def merge(self,nums1,m,nums2,n):
        midx=m-1
        nidx=n-1
        right=m+n-1

        while midx>=0:
            if midx>=0 and nums1[midx]>nums2[nidx]:
                nums1[right]=nums1[midx]
                midx=midx-1
            else:
                nums1[right]=nums2[nidx]
                nidx=nidx-1
            right=right-1


            