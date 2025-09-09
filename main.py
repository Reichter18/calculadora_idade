ano = 2025
nascimento = int(input("Em que ano nasceu??"))
idade = 0 

while ano > nascimento:
    idade = idade + 1 
    ano = ano - 1 
    
print(f"Sua idade é {idade}")