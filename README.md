# 🌞 Projeto GOODWE – Prototipagem Funcional e Integração

## 📘 1. Informações Iniciais
**Instituição:** FIAP

**Curso:** Ciência da Computação

**Turma:** 1CCPI  

**Disciplina:** Souluções em Energia Renováveis e Sustentáveis

**Projeto:** GOODWE – Prototipagem Funcional e Integração  

**Integrantes:**

                 Enzo Piazentin RM: 564216
                 Fernando de Almeida Godoi Martines - RM: 564820
                 Gabriel Ber Soares Tarone RM: 563520
                 Guilherme de Freitas Salgado RM: 562494
                 Vinicius Barbosa Gomes RM:564254

****
## 2. Projeto GOODWE – Passo a passo para rodar localmente

## 2.1 - Pré-requisitos

    - Python 3.11+ instalado (recomendado 3.11 ou 3.12)
    - Git (opcional)
    - No Windows: PowerShell

---
## 2.2 -  Criar / ativar o ambiente virtual (na raiz do projeto)

    Windows (PowerShell):
        python -m venv .venv
        .\.venv\Scripts\Activate
        
    macOS / Linux (bash/zsh):
        python3 -m venv .venv
        source .venv/bin/activate

---
**Dica: confirme que está no venv certo**

    Windows:
        where python
        where pip
    macOS / Linux:
        which python
        which pip

---
## 2.3 - Atualizar o instalador e instalar dependências
Sempre que ativar o venv pela 1ª vez:

    python -m pip install -U pip setuptools wheel
    pip install -r requirements.txt

Obs: O requirements.txt já inclui o pacote local=

    -e ./sems_portal_api_master
Ele será instalado em modo “editable”. Garanta que a pasta `sems_portal_api_master/`
está na raiz do projeto (mesmo nível do app.py).

---
## 2.4 - Configurar a chave do Gemini (.env)
Crie um arquivo chamado **.env** na raiz do projeto com a linha abaixo:

    GEMINI_API_KEY=coloque_sua_chave_aqui

(Dica: sem aspas. Se preferir usar aspas, também funciona.)

---
## 2.5 - Rodar a aplicação
Ainda com o venv ativo, na raiz do projeto:

    python -m streamlit run app.py
    (ou) 
    streamlit run app.py

O Streamlit abrirá no navegador. Para parar, use CTRL+C no terminal.

---
## 2.6 - Estrutura esperada (simplificada)
    .
    ├─ app.py
    ├─ Clima.py
    ├─ main.py
    ├─ portal_api.py
    ├─ requirements.txt
    ├─ .env
    └─ sems_portal_api_master/
       └─ sems_portal_api/ (código da lib SEMS)

---
## 2.7 - Problemas comuns e soluções rápidas
* **“No API_KEY or ADC found” ao perguntar algo na aba de I.A.:**

    → Verifique o arquivo .env e a variável GEMINI_API_KEY.
    → Reinicie o app após ajustar.

* **Pip/Streamlit aponta para outro venv antigo:**

    → Feche o terminal, abra novamente, ative este .venv e rode `where python` / `where pip`.

* **Erro “Microsoft Visual C++ 14.0 or greater is required” (Windows) ao instalar aiohttp/multidict:**

    → Instale os Build Tools: https://visualstudio.microsoft.com/visual-cpp-build-tools/
    → Depois rode novamente `pip install -r requirements.txt`.
    → Alternativa: usar Python 3.11/3.12 e versões com wheels precompilados.

* **Pastas com acentos/espaços no caminho (ex.: “Área de Trabalho”) podem causar bugs em alguns ambientes:**

    → Se der problema, mova o projeto para um caminho simples (ex.: C:\dev\goodwe\).

* **Tela “Goodwe Assistent - MVP” não carrega dados:**

    → Preencha Conta (SEMS), Senha, Região e o Power Station ID antes de clicar “Carregar dados da planta”.
    → O app valida e mostra aviso caso algo esteja faltando.

---
## 2.8 - Rodar novamente (resumo)
**Windows:**

    .\.venv\Scripts\Activate
    streamlit run app.py

**macOS / Linux:**

    source .venv/bin/activate
    streamlit run app.py

---

## 🎯 3. Descrição do Projeto
O projeto **GOODWE** tem como objetivo integrar diferentes tecnologias voltadas para energia renovável, automação residencial e eficiência energética.  
A proposta foi desenvolver um protótipo funcional que demonstra a sinergia entre:  

- Inversor híbrido  
- Sistema de carregamento veicular  
- Automação de baixa tensão  
- Controle e monitoramento por **assistente virtual**  

O sistema foi implementado em **Python** com interface em **Streamlit**, permitindo:  
- Visualização de dados de energia  
- Controle e simulação de comandos automatizados  
- Integração com **APIs externas** (clima e geolocalização)  
- Organização em repositório **GitHub**  

---

## ⚙️ 4. Justificativa Técnica
As tecnologias foram escolhidas com base nos seguintes critérios:  
- **Energia renovável:** integração de inversores híbridos e painéis solares.  
- **Automação inteligente:** comandos centralizados via interface.  
![alt text](9.png)
- **Eficiência energética:** monitoramento em tempo real.  
![alt text](3.png)
- **Baixa complexidade de uso:** interface simples construída em Streamlit.  
![alt text](1.png)
- **Escalabilidade:** possibilidade de integrar novos dispositivos IoT.  
![alt text](4.png) ![alt text](5.png) ![alt text](7.png)



---

## 🔗 5. Esquema de Integração dos Componentes
- **Painel Solar + Inversor GOODWE:** geração e conversão da energia  
- **Baterias:** armazenamento de energia  
- **Carregador Veicular:** abastecimento de veículos elétricos  
- **Automação de Baixa Tensão:** controle do consumo por cômodo  
- **Interface Web (Streamlit) + Assistente Virtual:** monitoramento e comandos 
![alt text](17.png) ![alt text](18.png) ![alt text](19.png) ![alt text](20.png)

![alt text](image.png)
---

## 📊 6. Resultados Obtidos
- Protótipo simulado com interface funcional  
- Consulta a dados de **clima e geolocalização** integrados
![alt text](11.png) ![alt text](12.png) ![alt text](13.png) ![alt text](14.png) ![alt text](15.png) ![alt text](16.png)  
- Estrutura modular no código, permitindo expansão futura  
- Demonstração clara da integração entre geração, armazenamento e consumo  

---

## 💰 7. Custo Estimado
| Componente                   | Valor Estimado (R$) |
|-------------------------------|----------------------|
| Painel Solar (500W)          | 1.200,00            |
| Inversor Híbrido Goodwe      | 5.000,00            |
| Baterias (Litio 48V)         | 4.500,00            |
| Carregador Veicular          | 3.000,00            |
| Sensores e Dispositivos IoT  | 800,00              |
| Infraestrutura e Automação   | 1.500,00            |
| **Total Estimado**           | **16.000,00**       |

---

## 📅 8. Cronograma
| Atividade                        | Status        |
|----------------------------------|---------------|
| Levantamento de requisitos       | ✅ Concluído  |
| Estruturação do repositório      | ✅ Concluído  |
| Implementação da interface (UI)  | ✅ Concluído  |
| Integração com APIs externas     | ✅ Concluído |
| Simulação de dados energéticos   | 🔄 Em andamento |
| Testes de integração             | 🔄 Em andamento   |
| Documentação final               | ⏳ Pendente   |

---

## 🌱 9. Contribuição das Tecnologias

### ☀️ Painel Solar  
- **Sustentabilidade:** gera energia limpa e renovável, reduzindo a dependência de fontes fósseis.  
- **Eficiência energética:** aproveita a radiação solar e reduz o consumo da rede elétrica.  
- **Automação inteligente:** pode ser integrado ao sistema para priorizar o uso da energia solar quando disponível.  

### 🔋 Inversor Híbrido Goodwe  
- **Sustentabilidade:** permite maior aproveitamento da energia solar armazenada, evitando desperdícios.  
- **Eficiência energética:** faz a conversão de energia de forma otimizada (CC → CA), minimizando perdas.  
- **Automação inteligente:** gerencia automaticamente a distribuição da energia entre rede, baterias e consumo da residência.  

### ⚡ Baterias (Lítio 48V)  
- **Sustentabilidade:** permitem armazenar o excedente da energia solar para uso posterior, reduzindo picos de demanda da rede.  
- **Eficiência energética:** garantem fornecimento estável e evitam desperdício de energia não consumida.  
- **Automação inteligente:** o sistema decide quando carregar/descarregar de forma otimizada.  

### 🚗 Carregador Veicular  
- **Sustentabilidade:** incentiva o uso de veículos elétricos, reduzindo emissões de carbono.  
- **Eficiência energética:** pode carregar em horários de baixa demanda ou quando há excedente solar.  
- **Automação inteligente:** integração com o sistema para recarga programada e priorização de fontes renováveis.  

### 🏠 Automação de Baixa Tensão (IoT)  
- **Sustentabilidade:** evita desperdício de energia ao desligar automaticamente equipamentos não utilizados.  
- **Eficiência energética:** permite controle individual por cômodo, otimizando o consumo.  
- **Automação inteligente:** sensores e comandos programáveis garantem decisões em tempo real.  

### 💻 Interface Web (Streamlit) + Assistente Virtual  
- **Sustentabilidade:** facilita a conscientização do usuário sobre seu consumo e uso de renováveis.  
- **Eficiência energética:** mostra dados em tempo real para tomada de decisão mais precisa.  
- **Automação inteligente:** centraliza os comandos e integra diferentes tecnologias em um único painel de controle.  

## 🛠️ 10. Tecnologias Utilizadas
- **Linguagem:** Python  
- **Framework:** Streamlit  
- **Bibliotecas:** Pandas, Numpy, Matplotlib, Aiohttp, Asyncio  
- **APIs Externas:** Clima, Geocoding  
- **Controle de versão:** GitHub  
- **Organização:** README.md, código modular, scripts separados  

