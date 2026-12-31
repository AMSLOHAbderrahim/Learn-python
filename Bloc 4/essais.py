# 1. Dans le deuxième exemple, pourquoi a vaut None ? Explique-le avec tes mots.
# parce qu'aucune valeur n'est retournée à la fonction
# 2. Change un assert pour qu’il soit faux, lance le programme et lis le message en partant de la dernière ligne. 
# def double(x):
#     return x * 2

# assert double(0) == 0
# assert double(4) == 8
# assert double(-1) == 2
# print("tout va bien")
# AssertionError 
#     assert double(-1) == 2
#            ^^^^^^^^^^^^^^^
# File "c:\Users\AMSLOH Abderrahim\Desktop\Learn_python\Bloc 4\essais.py", line 9, in <module> 

def mention(a):
    if a < 10 and a >= 0:
        return "Non admis"
    elif a < 12 and a >= 10:
        return "Passable"
    elif a < 14 and a >= 12:
        return "Assez bien"
    elif a < 16 and a >= 14:
        return "Bien"
    elif a <= 20 and a >= 16:
        return "Très bien"
    else:
        return "Note invalide"
print(mention(16))
print(mention(7))
print(mention(13))