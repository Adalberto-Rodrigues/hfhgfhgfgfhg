#1º questao da unidade 3
print('1º questao')
num1 = float(input('digiti um número: '))
num2 = float(input('digiti outro número: '))
soma = num1 + num2
subtracao = num1 - num2
multiplicacao = num1 * num2
print(f'sua soma é :', soma)
print (f'a subtracao é:', subtracao)
print (f'sua multiplicacao é:', multiplicacao)
#2º questao da unidade 3
print('2º questao')
base = float(input('digite o tamanho da base:'))
altura = float(input('digite o tamanho da sua altura :'))
area = (base * altura)/2
print(f'a area do triangulo é , {area}m')
#3º questao da unidade 3
print('3º questao')
valor_hora = float(input("digite quanto você ganha por hora:"))
horas_dia = float(input("digite quantas horas voce trabalha por dia:"))
salario_mensal = valor_hora * horas_dia * 5 * 4
print(f"vovê alcancou um valor de {salario_mensal} reais este mês")
#4º questao da unidade 3
print('4º questao')
idade = int(input("digite sua idade em anos: "))
dias_vividos = idade * 365
print(f"você viveu aproximadamente {dias_vividos} dias")
#5º questao da unidade 3
print('5º questao')
primeiro_nome = input("digite o seu primeiro nome:")
sobrenome  = input("digite seu sobrenome:")
nome_completo = primeiro_nome +' '+ sobrenome
print(f"seu nome completo é:{nome_completo}")
#6º questao da unidade 3
print('6º questao')
fahrenheit = float(input('digite a temperatura em fahrenheit:'))
celsius = (fahrenheit - 32) * 5/9
kelvin = celsius + 273.15
print(f'Temperatura em Celsius:{celsius: .2f} ºC')
print(f'Temperatura em Kelvin:{kelvin: .2f} ºK')
#7º questao da unidade 3
print('7º questao')
texto = input('digite uma string contendo apenas 0 e 1:')
quantidade_uns = texto.count('1')
print(f"A quantidades de 1's na string é: {quantidade_uns}")
#8º questao da unidade 3
print('8º questao')
palavra = input('digite uma palavra:')
invertida = palavra[::-1]
print(f'A palavra invertida é:{invertida}')
#9º questao da unidade 3
print('9º questao')
frase = input('digite uma frase:')
frase_sem_espaco = frase.replace(" ","")
print(f"Frase sem espaço. {frase_sem_espaco}")
#10º questao da unidade 3
print('10º questao')
frase1 = input('digite a primeira frase? ')
frase2 = input('digite a segunda frase? ')
frase1_modificada = frase1[::-1].replace('a', '*').replace('A', '*')
frase2_modificada = frase2[::-1].replace('a', '*').replace('A', '*')
print('frase 1 modificada:',frase1_modificada)
print('frase 2 modificada:',frase2_modificada)

