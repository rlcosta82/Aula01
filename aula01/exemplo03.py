# Valor de Entrada com input()
ano_atual =2026
nome = input('Insira um nome: ')
idade = int(input('Informe sua idade: '))
print(f'Oi {nome}, sua idade é {idade}')
print(type(idade))
ano_nasc = ano_atual - idade
print(f'Ano de nascimento {ano_nasc}')