# *args(accept any number of parameters,enter as tuple)
# **kwargs [key word arguments,any number of parameters,enter as dictionary]


def display_employee(**kwargs):
    print(kwargs ["name"])

display_employee(id = 12,name = "hari",deptment = "developer",n_place = "kakkanad",job_location= "thrissur")