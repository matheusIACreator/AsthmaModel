import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import streamlit as st

crises = ctrl.Antecedent(np.arange(0, 101, 1), 'crises')
saba = ctrl.Antecedent(np.arange(0, 101, 1), 'saba')
debito_expiratorio = ctrl.Antecedent(np.arange(0, 101, 1), 'debito_expiratorio')
gravidade = ctrl.Consequent(np.arange(0, 101, 1), 'gravidade')

crises['semanal'] = fuzz.trapmf(crises.universe, [0, 0, 30, 50])
crises['diario'] = fuzz.trapmf(crises.universe, [30, 50, 70, 90])
crises['continuo'] = fuzz.trapmf(crises.universe, [80, 90, 100, 100])

saba['semanal'] = fuzz.trapmf(saba.universe, [0, 0, 20, 40])
saba['diario'] = fuzz.trapmf(saba.universe, [20, 40, 60, 80])
saba['continuo'] = fuzz.trapmf(saba.universe, [80, 90, 100, 100])

debito_expiratorio['50-80'] = fuzz.trapmf(debito_expiratorio.universe, [0, 0, 20, 40])
debito_expiratorio['33-55'] = fuzz.trapmf(debito_expiratorio.universe, [20, 40, 60, 80])
debito_expiratorio['menos_33'] = fuzz.trapmf(debito_expiratorio.universe, [80, 90, 100, 100])

gravidade['moderada'] = fuzz.trimf(gravidade.universe, [0, 30, 60])
gravidade['aguda_grave'] = fuzz.trimf(gravidade.universe, [30, 60, 85])
gravidade['risco_vida'] = fuzz.trimf(gravidade.universe, [90, 100, 100])

rule1 = ctrl.Rule(crises['semanal'] | saba['semanal'] | debito_expiratorio['50-80'], gravidade['moderada'])
rule2 = ctrl.Rule(crises['diario'] | saba['diario'] | debito_expiratorio['33-55'], gravidade['aguda_grave'])
rule3 = ctrl.Rule(crises['continuo'] | saba['continuo'] | debito_expiratorio['menos_33'], gravidade['risco_vida'])

asthma_ctrl = ctrl.ControlSystem([rule1, rule2, rule3])

st.set_page_config(page_title="Classificador de Gravidade da Asma", layout="centered")
st.title("Classificador de Gravidade da Asma")

st.write("Insira os valores entre 0 e 100 para cada item:")

crises_val = st.slider("Crises (%)", 0, 100, 10)
saba_val = st.slider("Uso de SABA (%)", 0, 100, 20)
debito_val = st.slider("Débito Expiratório (%)", 0, 100, 20)

if st.button("Classificar"):
    asthma = ctrl.ControlSystemSimulation(asthma_ctrl)
    asthma.input['crises'] = crises_val
    asthma.input['saba'] = saba_val
    asthma.input['debito_expiratorio'] = debito_val
    asthma.compute()

    resultado = asthma.output['gravidade']

    if resultado < 60:
        classificacao = "Gravidade Moderada"
    elif resultado < 90:
        classificacao = "Gravidade Aguda Grave"
    else:
        classificacao = "Gravidade Risco de Vida"

    st.success(f"Resultado numérico: {resultado:.2f}")
    st.markdown(f"**Classificação:** {classificacao}")
