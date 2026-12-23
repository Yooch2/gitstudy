class Node:
    def __init__(self, data, left=None, right=None):
        self.data, self.left, self.right = data, left, right

#        A
#      /   \
#     B     C
#    / \   /
#   D   E F
tree = Node('A',
            Node('B', Node('D'), Node('E')),
            Node('C', Node('F')))

def preorder(n):   # 전위 : 루트 → 왼쪽 → 오른쪽
    if n: print(n.data, end=' '); preorder(n.left); preorder(n.right)

def inorder(n):    # 중위 : 왼쪽 → 루트 → 오른쪽
    if n: inorder(n.left); print(n.data, end=' '); inorder(n.right)

def postorder(n):  # 후위 : 왼쪽 → 오른쪽 → 루트
    if n: postorder(n.left); postorder(n.right); print(n.data, end=' ')

print("전위:", end=' '); preorder(tree)    # A B D E C F
print("\n중위:", end=' '); inorder(tree)   # D B E A F C
print("\n후위:", end=' '); postorder(tree) # D E B F C A
