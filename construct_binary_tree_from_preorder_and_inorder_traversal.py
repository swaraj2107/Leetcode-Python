class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> Optional[TreeNode]:
        in_map = {val: i for i, val in enumerate(inorder)}
        
        pre_idx = [0]

        def build(left, right):
            if left > right:
                return None

            root_val = preorder[pre_idx[0]]
            pre_idx[0] += 1
            
            root = TreeNode(root_val)

            if left == right:
                return root

            idx = in_map[root_val]

            root.left = build(left, idx - 1)
            root.right = build(idx + 1, right)

            return root

        return build(0, len(inorder) - 1)
