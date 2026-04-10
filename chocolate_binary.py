def chocolate_cut():
    """分巧克力问题（二分答案）"""
    import sys
    
    def can_cut(chocolates, side, k):
        """判断能否切出k块边长为side的巧克力"""
        count = 0
        for h, w in chocolates:
            count += (h // side) * (w // side)
            if count >= k:
                return True
        return False
    
    data = sys.stdin.read().strip().split()
    n, k = int(data[0]), int(data[1])
    chocolates = []
    
    for i in range(n):
        h = int(data[2*i + 2])
        w = int(data[2*i + 3])
        chocolates.append((h, w))
    
    # 二分查找最大边长
    left, right = 1, 100000
    
    while left < right:
        mid = (left + right + 1) // 2
        if can_cut(chocolates, mid, k):
            left = mid
        else:
            right = mid - 1
    
    print(left)
