raw_data = "   ahmed ali , 85 , 90 , 78 , 85   "
raw_data=raw_data.strip()
li=raw_data.split(',')
li_n=[]
li_w=[]
print (li)
for i ,y in  enumerate(li) :
    y=y.title()
    li[i]=y
for s in li :
    try:
        q=int(s)
        li_n.append(q)
    except:
       
        li_w.append(s)
print (li_n)
print(li_w)