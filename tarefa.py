print("=============================")
print("|                           |")
print("|      CALCULADORA DE IMC   |")
print("|                           |")
print("=============================")

nome = input("Qual seu nome?: ")
idade = int(input('Qual sua idade?: ')) 
peso = float(input("Qual seu peso?: "))
altura = float(input("Qual sua altura?: "))

imc = peso / (altura ** 2)

print(f"\nResultado: O seu IMC é de {imc:.2f}")

# Avaliação do IMC
if imc < 18.5:
    status = "abaixo do peso ideal"
elif 18.5 <= imc < 25:
    status = "no seu peso normal"
elif 25 <= imc < 30:
    status = "com sobrepeso"
elif 30 <= imc < 35:
    status = "com Obesidade Grau I"
elif 35 <= imc < 40:
    status = "com Obesidade Grau II"
else:
    status = "com Obesidade Grau III (Mórbida)"

print(f"{nome}, a classificação indica que você está {status}.")

# Nova funcionalidade: Sugestão de Dieta Certa Floripa
print("\n===========================================")
print("|  SUGESTÃO DE ROTINA - DIETA CERTA FLORIPA |")
print("===========================================")

if imc < 18.5:
    print("Objetivo: Ganho de peso saudável (Hipercalórica)")
    print("• Café da manhã: Vitamina de banana com aveia, pasta de amendoim e pão integral com ovos.")
    print("• Almoço: Arroz, feijão, filé de frango, azeite de oliva na salada e purê de batata.")
    print("• Jantar: Macarrão integral com carne moída magra e legumes.")
    print("Dica: Inclua castanhas, abacate e iogurte natural nos lanches intermediários!")

elif 18.5 <= imc < 25:
    print("Objetivo: Manutenção e Saúde Integrada (Normocalórica)")
    print("• Café da manhã: Pão integral com queijo branco, porção de frutas e café/chá.")
    print("• Almoço: Prato equilibrado (50% salada/legumes, 25% proteína magra, 25% carboidrato complexo).")
    print("• Jantar: Sopa de legumes com frango desfiado ou um omelete recheado com vegetais.")
    print("Dica: Mantenha a hidratação (pelo menos 2L de água) e a prática regular de exercícios.")

else: # Agrupa sobrepeso e obesidade para a mesma estratégia inicial
    print("Objetivo: Emagrecimento saudável (Déficit Calórico)")
    print("• Café da manhã: Ovos mexidos, mamão com sementes de chia e café sem açúcar.")
    print("• Almoço: Bastante folhas verdes, legumes no vapor, peixe ou frango grelhado e uma porção controlada de tubérculos (batata doce/mandioca).")
    print("• Jantar: Salada caprese ou filé de peixe com brócolis assado.")
    print("Dica: Aumente muito a ingestão de fibras e proteínas para gerar mais saciedade e evite alimentos ultraprocessados.")

print("\n⚠️ Lembrete: Estas são diretrizes alimentares gerais. Para um plano perfeitamente ajustado à sua rotina e biotipo, consulte sempre um nutricionista!")