# Classificador de Gravidade da Asma

<p align="center">
  <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/a/a0/Asthma_Reliever_Inhaler.svg/1200px-Asthma_Reliever_Inhaler.svg.png" alt="Asma" width="150"/>
</p>

## Sobre o Projeto

Este projeto implementa um classificador de gravidade da asma utilizando lógica fuzzy com Python, usando bibliotecas como <code>scikit-fuzzy</code> e <code>streamlit</code>. A aplicação recebe dados de sintomas e indicadores para categorizar a gravidade da condição em níveis moderada, aguda grave ou risco de vida.

## Tecnologias Utilizadas

<ul>
  <li>Python</li>
  <li>scikit-fuzzy</li>
  <li>NumPy</li>
  <li>Streamlit</li>
  <li>NetworkX</li>
  <li>SciPy</li>
</ul>

## Como Rodar

<pre>
git clone https://github.com/matheusIACreator/AsthmaModel.git
cd AsthmaModel
python -m venv .venv
.venv\Scripts\activate       # Windows
source .venv/bin/activate    # Linux/Mac
pip install -r requirements.txt
streamlit run asma_app.py
</pre>

## Exemplo de Uso

A aplicação apresenta sliders para inserir porcentagens relacionadas a crises, uso de SABA e débito expiratório, classificando automaticamente a gravidade da asma.

## Contato

<p>Matheus Masago<br>
<a href="mailto:matheu.masago@gmail.com">matheu.masago@gmail.com</a><br>
<a href="https://github.com/matheusIACreator" target="_blank">GitHub</a></p>
