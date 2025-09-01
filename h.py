height=float(input('请输入身高(m):'))
weight=float(input('请输入体重(kg):'))
BMI=weight/(height**2)
print(f"BMI值：{BMI:.2f}，分类：",end='')
if BMI<18.5:
    print("偏瘦")
elif BMI<=23.9:
    print("正常")
elif BMI<=27.9:
    print("超重")
else:
    print("肥胖")