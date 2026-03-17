
ft_list = ["Hello", "tata!"]
ft_tuple = ("Hello", "toto!")
ft_set = {"Hello", "tutu!"}
ft_dict = {"Hello": "titi!"}

ft_list[1] = "World!"
new_tuple = list(ft_tuple)
new_tuple[1] = "Portugal!"
ft_tuple = tuple(new_tuple)
ft_set.remove("tutu!")
ft_set.add("Lisboa!")
ft_dict.update({"Hello": "42Lisboa!"})

print(ft_list)
print(ft_tuple)
print(ft_set)
print(ft_dict)
