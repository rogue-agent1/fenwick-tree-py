class FenwickTree:
    def __init__(s,n): s.n=n;s.tree=[0]*(n+1)
    def update(s,i,delta):
        i+=1
        while i<=s.n: s.tree[i]+=delta;i+=i&(-i)
    def prefix_sum(s,i):
        i+=1;total=0
        while i>0: total+=s.tree[i];i-=i&(-i)
        return total
    def range_sum(s,l,r): return s.prefix_sum(r)-(s.prefix_sum(l-1) if l>0 else 0)
    @classmethod
    def from_array(cls,arr):
        ft=cls(len(arr))
        for i,v in enumerate(arr): ft.update(i,v)
        return ft
def demo():
    arr=[3,2,5,1,7,4,6,8]
    ft=FenwickTree.from_array(arr)
    print(f'Array: {arr}')
    print(f'Prefix sum [0..4]: {ft.prefix_sum(4)}')
    print(f'Range sum [2..5]: {ft.range_sum(2,5)}')
if __name__=="__main__": demo()
