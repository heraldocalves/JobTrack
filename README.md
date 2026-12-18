# JobTrack

**Sistema de busca e gerenciamento de oportunidades profissionais.**

O JobTrack é uma aplicação desenvolvida em Python para automatizar a busca, organização e acompanhamento de oportunidades de emprego e estágio.

O projeto surgiu de uma necessidade pessoal: centralizar as vagas encontradas em diferentes buscas, organizar as oportunidades de interesse e acompanhar os processos seletivos em andamento. A partir disso, desenvolvi uma aplicação que reúne essas funcionalidades em um único ambiente.

## Funcionalidades

- **Dashboard:** visualização geral das oportunidades e candidaturas, com indicadores e gráficos.
- **Buscador de vagas:** coleta automatizada de oportunidades utilizando a biblioteca JobSpy.
- **Banco de vagas:** armazenamento, consulta e organização das vagas coletadas.
- **Gerenciamento de candidaturas:** acompanhamento das etapas dos processos seletivos.
- **Gerenciamento de currículos:** cadastro e organização de diferentes versões de currículo.

## Tecnologias utilizadas

- **Python:** desenvolvimento da aplicação e processamento dos dados.
- **Pandas:** tratamento, limpeza e organização dos dados coletados.
- **JobSpy:** coleta automatizada de oportunidades.
- **SQLite:** armazenamento e gerenciamento das informações.
- **SQL:** consultas, relacionamentos e manipulação do banco de dados.
- **Streamlit:** desenvolvimento da interface web.
- **Altair:** criação de visualizações e gráficos.

## Como funciona

O JobTrack realiza a coleta de oportunidades por meio da biblioteca JobSpy, utilizando o Indeed como fonte de dados na versão atual.

Após a coleta, os dados passam por etapas de tratamento, padronização e remoção de duplicidades. Em seguida, as informações são armazenadas em um banco de dados SQLite.

A aplicação permite consultar as vagas, acompanhar candidaturas e gerenciar currículos por meio de uma interface desenvolvida com Streamlit.

## Capturas de tela

### Dashboard
![Dashboard](assets/dashboard.png)

### Buscador de vagas
![Buscador de vagas](assets/buscador.png)

### Banco de vagas
![Banco de vagas](assets/banco_vagas.png)

### Candidaturas
![Candidaturas](assets/candidaturas.png)

### Currículos
![Currículos](assets/curriculos.png)

## Estrutura do projeto

```text
JobTrack/
│
├── collector/       # Coleta e tratamento de dados
├── database/        # Conexão e operações com SQLite
├── interface/       # Páginas da aplicação Streamlit
├── assets/          # Capturas de tela
├── app.py           # Ponto de entrada da aplicação
└── README.md
```

## Objetivo de desenvolvimento

O desenvolvimento do JobTrack proporcionou experiência prática com integração entre Python e SQL, manipulação de dados, automação de processos, modelagem de banco de dados e desenvolvimento de interfaces interativas.

O projeto também serviu como oportunidade para aplicar conceitos de organização de código, modularização e controle de versão com Git e GitHub.

---

**Status:** Versão 1.0 — Implementada e funcional.
