# a=234
# print(a)
# print(type(a))

# class People():
#     def __init__(self):
#         pass
#     def eat(self):
#         print("i am eating")

# zhuazhua = People()
# zhuazhua.eat()
score = {"scd":30,"wd":20}
print(score.get("scd"))  # 如果没有sc，不会报错，返回None
print(score["scd"])  # 如果没有sc，会报错