import streamlit as st

# Configura o título e o ícone da aba do navegador
st.set_page_config(page_title="Calculadora de IMC", page_icon="🍏")

# Cabeçalho da página
st.title("Calculadora de IMC 📊")
st.subheader("Dieta Certa Floripa")
st.write("Preencha seus dados abaixo para descobrir seu IMC e receber uma sugestão de rotina alimentar.")

# Criando colunas para organizar os campos na tela
col1, col2 = st.columns(2)

with col1:
    nome = st.text_input("Qual seu nome?")
    idade = st.number_input("Qual sua idade?", min_value=1, max_value=120, step=1)

with col2:
    # O format="%.2f" permite usar números decimais
    peso = st.number_input("Qual seu peso (kg)?", min_value=0.0, format="%.2f")
    altura = st.number_input("Qual sua altura (m)?", min_value=0.0, format="%.2f")

# O botão que dispara o cálculo
if st.button("Calcular meu IMC"):
    
    # Validação para evitar divisão por zero caso a pessoa clique antes de preencher
    if nome == "" or peso == 0 or altura == 0:
        st.warning("Por favor, preencha todos os campos antes de calcular!")
    else:
        # A mesma fórmula que você já havia feito
        imc = peso / (altura ** 2)
        
        # Exibe o número em destaque
        st.metric(label="Seu IMC", value=f"{imc:.2f}")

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

        # Mensagem de sucesso (aparece numa caixa verde)
        st.success(f"{nome}, a classificação indica que você está {status}.")

        # Bloco de sugestão de dieta usando expansor (sanfona)
        with st.expander("Ver Sugestão de Rotina - Dieta Certa Floripa", expanded=True):
            if imc < 18.5:
                st.markdown("**Objetivo:** Ganho de peso saudável (Hipercalórica)")
                st.markdown("- **Café da manhã:** Vitamina de banana com aveia, pasta de amendoim e pão integral com ovos.")
                st.markdown("- **Almoço:** Arroz, feijão, filé de frango, azeite de oliva na salada e purê de batata.")
                st.markdown("- **Jantar:** Macarrão integral com carne moída magra e legumes.")
                st.info("Dica: Inclua castanhas, abacate e iogurte natural nos lanches intermediários!")

            elif 18.5 <= imc < 25:
                st.markdown("**Objetivo:** Manutenção e Saúde Integrada (Normocalórica)")
                st.markdown("- **Café da manhã:** Pão integral com queijo branco, porção de frutas e café/chá.")
                st.markdown("- **Almoço:** Prato equilibrado (50% salada, 25% proteína magra, 25% carbo complexo).")
                st.markdown("- **Jantar:** Sopa de legumes com frango desfiado ou um omelete com vegetais.")
                st.info("Dica: Mantenha a hidratação (pelo menos 2L de água) e a prática de exercícios.")

            else:
                st.markdown("**Objetivo:** Emagrecimento saudável (Déficit Calórico)")
                st.markdown("- **Café da manhã:** Ovos mexidos, mamão com chia e café sem açúcar.")
                st.markdown("- **Almoço:** Bastante folhas verdes, legumes no vapor, peixe ou frango grelhado.")
                st.markdown("- **Jantar:** Salada caprese ou filé de peixe com brócolis assado.")
                st.info("Dica: Aumente muito a ingestão de fibras e proteínas para gerar mais saciedade.")

            st.caption("⚠️ Lembrete: Estas são diretrizes alimentares gerais. Para um plano perfeitamente ajustado à sua rotina e biotipo, consulte sempre um nutricionista!")