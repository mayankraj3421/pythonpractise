x={'a':2,'b':8,'w':6,'r':9,'t':8}
element=[]
y=0
for value in x:

    if x[value] not in element:
      element.append(x[value])
      print(element)
    else:
      y=x[value]
print(y)
