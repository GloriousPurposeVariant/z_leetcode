class Solution:
    
    
    def deleteNode(self, root: TreeNode | None, key: int) -> TreeNode | None:
        if not root:
            return root
        curr, parent = root, None
        while curr:
            if key == curr.val:
                break
            parent = curr
            curr = curr.left if key < curr.val else curr.right
        if not curr:
            return root
        if curr.left and curr.right:
            pred = curr.left
            while pred.right:
                pred = pred.right
            pred.right = curr.right

            if parent is None:
                return curr.left
            if curr is parent.left:
                parent.left = curr.left
            else:
                parent.right = curr.left
            
            return root

        child = curr.left or curr.right
        if parent is None:
            return child
        if parent.left == curr:
            parent.left = child
        else:
            parent.right = child
        
        return root