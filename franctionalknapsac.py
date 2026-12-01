#greedy approach
def knapsack01(weight,prices,w):
    n=len(weight)
    items=[]
    for i in range (n):
        ratio=prices[i]/weight[i]
        items.append((ratio,weight[i],prices[i],i))
    items.sort(key =lambda x:x[0],reverse=True)
    total_profit=0
    selected_items=[]
    for ratio,wt,pr,idx in items:
        if(wt<w):
            selected_items.append((idx,1))
            total_profit+=pr
            w-=wt
        else:
            frac=w/wt
            total_profit=total_profit+(pr*frac)
            selected_items.append((idx,frac))
            w=0
            break
    print("Total profit:",total_profit)
    print("Selected items:",selected_items)


weight=[10, 20, 30, 40, 50]
prices=[60, 100, 120, 240, 300]
w=100  # maximum carring weight capacity of bag 
knapsack01(weight,prices,w)


