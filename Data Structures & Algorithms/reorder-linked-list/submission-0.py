# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        #  store in stack and pop it and add it 
        stack=[]
        temp=head
        while temp:
            stack.append(temp)
            temp=temp.next
        i,n=0,len(stack)
        curr,prev=head,None
        if n % 2 == 0:
            #even 
            itr=n//2 
        else:
            itr = n//2 +1
        while i< itr:
            next=curr.next
            prev=stack.pop()
            curr.next=prev
            prev.next=next
            curr=next
            i+=1
        prev.next=None
        # return head

