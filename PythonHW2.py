###hw2



#items
tax=0.09
p=["apple","banana","milk","bread"]
c=[0.99,0.50,3.25,2.50]



#functions for pos



def recipt(it,s,t,tot,pay,g,d):
    print("RECEIPT")
    for x in it:print(f"{x['n']}(x{x['q']})=${x['u']:.2f}=${x['l']:.2f}")
    print("stotal:",s)
    print("tax:",t)
    print("total:",tot)
    print("payment type:",pay)
    print("paid:",g)
    print("change:",d)


def lookup(n):
    n=n.lower()
    for i in range(len(p)):
        if p[i].lower()==n:return c[i]
    return None


def finditem():
    it=[];sub=0.0
    print("start scanning tpye 'done' when done")
    while True:
        nm=input("Item name:")
        if nm.lower()=="done":break
        q=int(input("Qty:"))
        pr=lookup(nm)
        if pr!=None:print(f"Price: ${pr:.2f}")
        else:pr=float(input("Enter price: $"))
        ln=q*pr;sub+=ln
        it.append({"n":nm,"q":q,"u":pr,"l":ln})
        print(f"Subtotal: ${sub:.2f}")
    return it,sub


def taxes(s):
    t=s*tax;tot=s+t
    return round(s,2),round(t,2),round(tot,2)





def cl(tot):
    print(f"Amount due: ${tot:.2f}")
    g=0.0
    while round(g,2)<tot:
        g+=float(input("Cash: $"))
    return round(g,2)


def ch(g,tot):
    d=round(g-tot,2)
    ct=int(d*100)
    if ct<=0:return d,[]
    v=[10000,5000,2000,1000,500,100,25,10,5,1]
    n=["$100","$50","$20","$10","$5","$1","Q","D","N","P"]
    out=[];r=ct
    for nm,val in zip(n,v):
        cn=r//val
        if cn>0:out.append((nm,cn));r%=val
    return d,out




def pt():
    while True:
        x=input("Payment (card/cash):")
        if x.lower() in["card","cash"]:return x.lower()




######main stuff
it,sub = finditem()
if len(it)==0:
    print("No items.")
else:
    s,t,tot = taxes(sub)
    print("Total due:", tot)
    pay = pt()

    if pay=="card":
        g = tot
        d = 0
        bd = []
    else:
        g = cl(tot)
        d,bd = ch(g,tot)

    if d>0:
        print("Change:", d)
        for nm,cn in bd:
            print(cn,"x",nm)

    recipt(it,s,t,tot,pay,g,d)