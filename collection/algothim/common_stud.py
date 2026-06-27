ds_students=["abin","hari","revin","helvin","sreerag"]

da_students=["kishore","jiny","hari","john","revin"]

#display common students in both the list

ds_set=set(ds_students)
da_set=set(da_students)

common_stu=ds_set.intersection(da_set)
print(common_stu)