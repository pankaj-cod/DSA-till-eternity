class Solution:
    def sumSubarrayMins(self, arr: list[int]) -> int:
        n = len(arr)

        def getnsl(arr):
            st1 = []
            ans = [0]*len(arr)
            for i in range(len(arr)):
                if len(st1)==0:
                    ans[i] = - 1
                else:
                    while (len(st1)!=0 and arr[st1[-1]]>arr[i]):
                        st1.pop()
                    if len(st1)==0:
                        ans[i] = -1 
                    else:
                        ans[i] = st1[-1]
                st1.append(i)
            return ans

        def getnsr(arr):
            st1 = []
            ans = [0]*len(arr)

            for i in range(len(arr)-1,-1,-1):
                if len(st1)==0:
                    ans[i] = len(arr)
                else:
                    while (len(st1)!=0 and arr[st1[-1]]>=arr[i]):  # we have to put equal to in either of nsl or nsr to cater duplicates 
                        st1.pop()
                    if len(st1)==0:
                        ans[i] = len(arr)
                    else:
                        ans[i] = st1[-1]
                st1.append(i)
            return ans



        ans = 0
        nsl = getnsl(arr)
        nsr = getnsr(arr)
        for k in range(len(arr)):
                
 
                ls = k-nsl[k]
                rs = nsr[k]-k
                totalways = ls*rs
                totalsum = arr[k]*totalways

                ans = (ans+totalsum)%(10**9+7)
        return ans





        # for i in range(len(arr)):
        #     if len(st1)==0:
        #         nsl[i]=-1
        #         st1.append(i)
        #     elif arr[st1[-1]]>arr[i]:
        #         st1.pop()
        #         nsl[i]=-1
        #         st1.append(i)
        #     else:
        #         nsl[i]=st1[-1]
        #         st1.pop()
        #         st1.append(i)
        
       
        # for j in range(len(arr)-1,-1,-1):
        #     if len(st2)==0:
        #         nsr[j]=-1
        #         st2.append(j)
        #     elif arr[st2[-1]]>arr[j]:
        #         st2.pop()
        #         nsr[j]=-1
        #         st2.append(j)
        #     else:
        #         nsr[j]=st2[-1]
        #         st2.pop()
        #         st2.append(j)
        