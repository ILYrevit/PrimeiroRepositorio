# Hypertrophy Coach Pro (HCP)

**Versão 1.0.0**

Um assistente de IA completo e personalizado especializado em hipertrofia muscular, oferecendo suporte em treino, nutrição, acompanhamento de progresso e motivação.

---

## Sobre o Projeto

O **Hypertrophy Coach Pro (HCP)** é uma aplicação Python desenvolvida para guiar usuários através de todas as fases da hipertrofia muscular, desde a criação de planos personalizados até o acompanhamento contínuo de progresso.

### Principais Características

- **Personalização Total**: Planos adaptados ao biotipo, nível de experiência e objetivos específicos
- **Abordagem Holística**: Integração de treino, nutrição e recuperação/mentalidade
- **Base Científica**: Recomendações baseadas em evidências atualizadas
- **Sobrecarga Progressiva**: Sistemas automáticos de progressão de treino
- **Acompanhamento Inteligente**: Análise de progresso com sugestões de ajustes

---

## Funcionalidades

### 1. Coleta de Dados Personalizada
- Perfil completo do usuário
- Análise de composição corporal (IMC, massa magra, gordura corporal)
- Objetivos específicos (ganho de massa, recomposição, perda de gordura)

### 2. Gerador de Plano de Treino
- Divisões personalizadas (ABC, ABCD, ABCDE, ABCDEF)
- Adaptação ao local de treino (academia ou home-gym)
- Progressão automática baseada em evidências
- Exercícios específicos por grupo muscular

### 3. Calculadora Nutricional
- Cálculo de TMB (Taxa Metabólica Basal)
- Cálculo de TDEE (Gasto Calórico Total)
- Distribuição de macronutrientes (Proteínas, Carboidratos, Gorduras)
- Sugestões de timing de refeições
- Fontes alimentares recomendadas

### 4. Sistema de Acompanhamento
- Registro de progresso semanal
- Análise de tendências (peso, força, energia)
- Sugestões automáticas de ajustes
- Histórico completo de evolução

### 5. Coach de Motivação
- Mensagens motivacionais contextualizadas
- Estratégias de formação de hábitos (baseado em "Atomic Habits")
- Dicas de otimização do sono
- Guia de suplementação baseado em evidências
- Desenvolvimento de mentalidade de crescimento

---

## Instalação

### Pré-requisitos

- Python 3.7 ou superior
- pip (gerenciador de pacotes Python)

### Passos

1. Clone o repositório:
```bash
git clone https://github.com/ILYrevit/PrimeiroRepositorio.git
cd PrimeiroRepositorio
```

2. (Opcional) Crie um ambiente virtual:
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate  # Windows
```

3. Instale as dependências:
```bash
pip install -r requirements.txt
```

---

## Como Usar

### Execução

Execute o programa principal:

```bash
python main.py
```

### Fluxo de Uso Recomendado

1. **Primeira Vez**:
   - Execute a opção 1 para coletar seus dados
   - Seja o mais específico possível nas respostas

2. **Gerar Planos**:
   - Opção 2: Gere seu plano de treino personalizado
   - Opção 3: Gere seu plano nutricional

3. **Acompanhamento**:
   - Opção 4: Registre seu progresso semanalmente
   - O sistema irá sugerir ajustes automáticos baseado na sua evolução

4. **Ajustes e Motivação**:
   - Opção 5: Solicite ajustes específicos quando necessário
   - Opção 6: Acesse conteúdo motivacional e educacional

---

## Estrutura do Projeto

```
PrimeiroRepositorio/
│
├── main.py                          # Aplicação principal
├── README.md                        # Este arquivo
├── requirements.txt                 # Dependências do projeto
│
├── hypertrophy_coach_pro/
│   ├── hypertrophy_coach_pro.py    # Classe principal do HCP
│   │
│   ├── modules/
│   │   ├── __init__.py
│   │   ├── user_profile.py         # Gerenciamento de perfil
│   │   ├── training_plan.py        # Gerador de treino
│   │   ├── nutrition_plan.py       # Calculadora nutricional
│   │   ├── progress_tracker.py     # Acompanhamento de progresso
│   │   └── motivation_coach.py     # Sistema de motivação
│   │
│   └── data/                        # Dados do usuário (gerado automaticamente)
│       ├── user_profile.json        # Perfil salvo
│       └── progress_history.json    # Histórico de progresso
│
└── Apresentação.txt                 # Arquivo de apresentação
```

---

## Princípios Científicos Aplicados

### Sobrecarga Progressiva
O HCP aplica o princípio fundamental da hipertrofia: desafiar constantemente os músculos com cargas progressivamente maiores.

**Progressão Recomendada**:
- Semanas 1-2: Aprendizado de técnica
- Semanas 3-4: Aumento de carga (2.5-5kg)
- Semanas 5-6: Aumento de volume (séries extras)
- Semana 7: Deload (redução de 40% para recuperação)

### Distribuição de Macronutrientes

**Proteína**: 1.8-2.2g/kg de peso corporal
- Essencial para síntese proteica muscular
- Distribuída em 4-6 refeições

**Carboidratos**: Ajustado baseado em objetivo
- Energia para treinos intensos
- Recuperação de glicogênio muscular

**Gorduras**: 20-30% das calorias totais
- Saúde hormonal
- Absorção de vitaminas lipossolúveis

### Recuperação e Sono

- **7-9 horas de sono**: Janela de liberação de GH (hormônio do crescimento)
- **Hidratação**: 35ml × peso corporal (kg)
- **Descanso entre treinos**: Recuperação muscular completa

---

## Avisos Importantes

⚠️ **ATENÇÃO**:
- Este é um sistema **educacional** baseado em evidências científicas
- **Sempre consulte um médico** antes de iniciar qualquer programa de exercícios
- **Sempre consulte um nutricionista** para orientação nutricional personalizada
- Pessoas com condições médicas precisam de acompanhamento profissional
- Se sentir dores articulares ou desconforto anormal, pare e procure um profissional

---

## Tecnologias Utilizadas

- **Python 3.7+**: Linguagem principal
- **JSON**: Armazenamento de dados do usuário
- **Princípios de POO**: Arquitetura modular e escalável

---

## Contribuindo

Contribuições são bem-vindas! Para contribuir:

1. Faça um fork do projeto
2. Crie uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. Push para a branch (`git push origin feature/AmazingFeature`)
5. Abra um Pull Request

---

## Roadmap Futuro

- [ ] Interface gráfica (GUI)
- [ ] Integração com APIs de fitness trackers
- [ ] Biblioteca de vídeos de execução de exercícios
- [ ] Sistema de comunidade (accountability partners)
- [ ] Exportação de planos em PDF
- [ ] Aplicativo mobile (iOS/Android)
- [ ] Integração com IA para análise de fotos de progresso

---

## Referências Científicas

- Schoenfeld, B. J. (2010). The mechanisms of muscle hypertrophy and their application to resistance training.
- Phillips, S. M., & Van Loon, L. J. (2011). Dietary protein for athletes: from requirements to optimum adaptation.
- Helms, E. R., Aragon, A. A., & Fitschen, P. J. (2014). Evidence-based recommendations for natural bodybuilding contest preparation.
- Clear, J. (2018). Atomic Habits: An Easy & Proven Way to Build Good Habits & Break Bad Ones.

---

## Licença

Este projeto é distribuído sob a licença MIT. Veja o arquivo `LICENSE` para mais informações.

---

## Contato e Suporte

Para dúvidas, sugestões ou suporte:

- **GitHub Issues**: [https://github.com/ILYrevit/PrimeiroRepositorio/issues](https://github.com/ILYrevit/PrimeiroRepositorio/issues)
- **Documentação**: Consulte este README ou o menu de ajuda dentro da aplicação (Opção 8)

---

## Agradecimentos

Agradecimentos especiais à comunidade científica de fitness e nutrição que tornou possível a criação de um sistema baseado em evidências sólidas.

---

**Desenvolvido com dedicação para ajudar você a alcançar seus objetivos de hipertrofia!**

💪 **Continue forte e consistente!**
