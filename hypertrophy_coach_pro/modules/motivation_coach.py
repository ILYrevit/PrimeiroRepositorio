"""
Módulo de Motivação e Psicologia Comportamental

Fornece suporte motivacional, dicas de formação de hábitos
e estratégias psicológicas para manter a consistência.
"""

import random
from typing import List, Dict


class MotivationCoach:
    """
    Coach de motivação e psicologia comportamental

    Fornece mensagens motivacionais contextualizadas e
    estratégias baseadas em psicologia para formação de hábitos.
    """

    def __init__(self):
        """Inicializa o coach de motivação"""
        self.messages = self._initialize_messages()
        self.habit_strategies = self._initialize_habit_strategies()
        self.sleep_tips = self._initialize_sleep_tips()
        self.supplement_info = self._initialize_supplement_info()

    def _initialize_messages(self) -> Dict[str, List[str]]:
        """
        Inicializa mensagens motivacionais por contexto

        Returns:
            Dict: Mensagens organizadas por contexto
        """
        return {
            "geral": [
                "💪 A consistência supera a intensidade. Apareça todos os dias, mesmo nos dias difíceis.",
                "🔥 Cada treino é um tijolo na construção do seu corpo ideal. Não pule tijolos!",
                "⚡ Resultados não vêm de um treino perfeito, vêm de treinos consistentes.",
                "🎯 Foco no processo, não apenas no resultado. Aproveite a jornada!",
                "💯 Você está 100% no controle do seu esforço. Dê o seu melhor hoje!",
                "🏆 Campeões são construídos nos dias em que ninguém está assistindo.",
                "⏰ O melhor momento para começar foi ontem. O segundo melhor é agora!",
                "🚀 Progresso > Perfeição. Não busque ser perfeito, busque ser melhor que ontem."
            ],
            "pre_treino": [
                "💪 Hora de treinar! Lembre-se: a dor que você sente hoje será a força que sentirá amanhã.",
                "🔥 Vamos lá! Faça deste treino uma obra-prima. Conexão mente-músculo em cada rep!",
                "⚡ Seu único rival é quem você foi ontem. Vá quebrar seus próprios recordes!",
                "🎯 Foco total! Este treino é um investimento no seu futuro. Não desperdice!",
                "💯 Energia alta! Transforme essa sessão em ganhos reais. Cada série conta!",
                "🏋️ Visualize seus músculos crescendo a cada repetição. Mente e corpo conectados!"
            ],
            "pos_treino": [
                "✅ Treino concluído! Você investiu no seu futuro. Agora é hora de recuperar!",
                "🎉 Parabéns! Mais um passo em direção ao seu objetivo. A recuperação começa agora!",
                "💪 Missão cumprida! Seu corpo está se reconstruindo mais forte. Nutra-o bem!",
                "🏆 Você apareceu e deu o seu melhor. Isso é tudo que importa. Recupere-se!",
                "⚡ Excelente sessão! Agora foca em: proteína, sono e hidratação. Seus músculos agradecem!"
            ],
            "desmotivado": [
                "😔 Sentindo-se desmotivado? Normal! Motivação flutua, mas disciplina é constante.",
                "🔄 Dias ruins acontecem. O que importa é não desistir. Amanhã é um novo dia!",
                "💭 Lembre-se do PORQUÊ você começou. Aquela versão de você está te esperando!",
                "🌟 Nem todo dia será perfeito, mas todo esforço conta. Continue aparecendo!",
                "🎯 Você já superou 100% dos seus dias ruins até agora. Mais este você supera!",
                "💪 A transformação real acontece quando você treina mesmo sem vontade. É aí que você cresce!"
            ],
            "platô": [
                "📊 Platôs são normais! Seu corpo se adaptou. Hora de mudar estímulos!",
                "🔄 Estagnado? Revise: calorias, volume de treino, sono, estresse. Ajuste o que for necessário!",
                "⚡ Platôs são oportunidades disfarçadas. Seu corpo precisa de um novo desafio!",
                "📈 Paciência + Ajustes = Quebra de platô. Continue confiante no processo!",
                "🎯 Seu corpo é inteligente e se adapta rápido. Tempo de aplicar sobrecarga progressiva!"
            ],
            "recuperacao": [
                "😴 Sono é ANABÓLICO! É quando seus músculos crescem. Priorize 7-9h por noite!",
                "💧 Hidratação é chave para recuperação. Beba água constantemente!",
                "🧘 Recuperação ativa (caminhada leve, alongamento) > ficar parado completamente.",
                "🍖 Proteína é construção. Garanta que está consumindo o suficiente diariamente!",
                "⏰ Overtraining é real! Se estiver exausto, tire um dia extra de descanso. Seus ganhos agradecem!",
                "🛀 Recovery não é preguiça, é parte do treino. Respeite seu corpo!"
            ],
            "nutricao": [
                "🥗 Você não pode treinar mais forte que uma dieta ruim. Nutrição = 70% dos resultados!",
                "🍽️ Coma para alimentar seus músculos, não apenas para saciar fome!",
                "📊 Proteína em todas as refeições = crescimento muscular otimizado!",
                "💧 Desidratação = performance reduzida. Mantenha garrafa de água sempre por perto!",
                "🎯 Consistência nutricional > dieta perfeita. Acerte 80-90% do tempo e você terá resultados!",
                "⚖️ Seu corpo é reflexo do que você come. Escolha combustível de qualidade!"
            ]
        }

    def _initialize_habit_strategies(self) -> Dict[str, str]:
        """
        Inicializa estratégias de formação de hábitos

        Returns:
            Dict: Estratégias organizadas por tema
        """
        return {
            "atomic_habits": """
╔══════════════════════════════════════════════════════════════════════╗
║         ESTRATÉGIAS DE FORMAÇÃO DE HÁBITOS (Atomic Habits)           ║
╚══════════════════════════════════════════════════════════════════════╝

📚 Baseado em "Hábitos Atômicos" de James Clear

1️⃣  TORNE O HÁBITO ÓBVIO:
   • Prepare sua roupa de treino na noite anterior
   • Deixe o shaker de proteína visível na cozinha
   • Coloque lembretes no celular
   • Vincule treino a uma rotina existente ("Depois do café, vou treinar")

2️⃣  TORNE O HÁBITO ATRAENTE:
   • Crie uma playlist motivacional só para treinos
   • Vista roupas que te fazem sentir bem
   • Treine com alguém ou em grupo (accountability)
   • Recompense-se após completar uma semana de treinos

3️⃣  TORNE O HÁBITO FÁCIL:
   • Reduza fricção: academia perto de casa/trabalho
   • Comece pequeno: 20min > 0min
   • Prepare refeições no domingo (meal prep)
   • Use a regra dos 2 minutos: "Vou só colocar roupa de treino" → você acaba treinando

4️⃣  TORNE O HÁBITO SATISFATÓRIO:
   • Registre cada treino (efeito "não quebrar a corrente")
   • Tire fotos de progresso mensais
   • Celebre pequenas vitórias
   • Use um tracker visual (calendário, app)

═══════════════════════════════════════════════════════════════════════

🎯 IDENTITY-BASED HABITS (Hábitos baseados em identidade):

Ao invés de: "Eu quero ficar forte"
Pense: "Eu SOU uma pessoa que treina"

Ao invés de: "Eu preciso comer saudável"
Pense: "Eu SOU uma pessoa que cuida da nutrição"

Cada ação é um voto para o tipo de pessoa que você quer ser!

═══════════════════════════════════════════════════════════════════════
""",
            "consistency": """
╔══════════════════════════════════════════════════════════════════════╗
║              MANTENDO A CONSISTÊNCIA A LONGO PRAZO                   ║
╚══════════════════════════════════════════════════════════════════════╝

🔄 CONSISTÊNCIA > INTENSIDADE

❌ Errado: Treinar 2h por dia por 1 semana e desistir
✅ Certo: Treinar 45min 4x/semana por meses/anos

═══════════════════════════════════════════════════════════════════════

📊 A REGRA DO 1%:

Se você melhorar 1% todo dia, em 1 ano você estará 37x melhor!
1.01^365 = 37.78

Foque em pequenas melhorias constantes:
• +2.5kg na barra esta semana
• +1 repetição extra
• +10g proteína por dia
• +30min de sono

═══════════════════════════════════════════════════════════════════════

🛡️ DEFESAS CONTRA DESISTÊNCIA:

1. TENHA UM PLANO B:
   Academia fechada? → Treino em casa preparado
   Sem tempo? → Treino de 20min disponível

2. EVITE PERFECCIONISMO:
   Treino ruim > sem treino
   Dieta 80% ok > dieta 0% ok

3. ANTECIPE OBSTÁCULOS:
   Viagem? → Pesquise academia do hotel antes
   Festa no fim de semana? → Ajuste calorias durante a semana

4. ACCOUNTABILITY:
   • Conte seu objetivo a alguém
   • Poste progresso (redes sociais)
   • Treine com parceiro
   • Contrate um coach

═══════════════════════════════════════════════════════════════════════

⚠️ QUANDO QUEBRAR A CORRENTE:

Você VAI perder alguns dias. É NORMAL!

Regra: NUNCA perca 2 dias seguidos!
• Perdeu 1 dia? Ok, acontece
• 2 dias? ALERTA VERMELHO - volte imediatamente!

Cada dia perdido dificulta o retorno. Seja intransigente com a regra dos 2 dias!

═══════════════════════════════════════════════════════════════════════
""",
            "mindset": """
╔══════════════════════════════════════════════════════════════════════╗
║                    MENTALIDADE DE CRESCIMENTO                        ║
╚══════════════════════════════════════════════════════════════════════╝

🧠 FIXED vs. GROWTH MINDSET

❌ MENTALIDADE FIXA:
   "Não tenho genética para isso"
   "Sou ectomorfo, não consigo crescer"
   "Já tentei e não funcionou"

✅ MENTALIDADE DE CRESCIMENTO:
   "Ainda não desenvolvi, mas vou aprender"
   "Minha genética é um fator, mas não o único"
   "Vou tentar uma abordagem diferente desta vez"

═══════════════════════════════════════════════════════════════════════

🎯 PROCESSO vs. RESULTADO

Foco no RESULTADO (problemático):
• "Quero ganhar 10kg de massa"
• "Quero ter 40cm de braço"
→ Gera ansiedade, frustração quando demora

Foco no PROCESSO (sustentável):
• "Vou treinar 4x/semana sem falhar"
• "Vou consumir 150g proteína todos os dias"
• "Vou dormir 8h por noite"
→ Você controla o processo, resultados são consequência!

═══════════════════════════════════════════════════════════════════════

💪 AUTOCONFIANÇA vs. COMPARAÇÃO

⚠️ COMPARAÇÃO É A LADRA DA ALEGRIA!

Não compare seu capítulo 1 com o capítulo 20 de outra pessoa.

Instagram/redes sociais mostram highlights, não a realidade:
• Pessoas que treinam há anos
• Uso de PEDs (nem sempre declarado)
• Ângulos, luz, filtros profissionais
• Genética privilegiada

SUA ÚNICA COMPETIÇÃO: Você de ontem!

═══════════════════════════════════════════════════════════════════════

🏆 CELEBRE PEQUENAS VITÓRIAS:

• Conseguiu fazer 1 rep a mais? VITÓRIA!
• Seguiu a dieta por 1 dia inteiro? VITÓRIA!
• Acordou cedo para treinar? VITÓRIA!
• Escolheu água ao invés de refri? VITÓRIA!

Cada pequena vitória reforça sua identidade como "pessoa que cuida do corpo"!

═══════════════════════════════════════════════════════════════════════
"""
        }

    def _initialize_sleep_tips(self) -> str:
        """
        Inicializa dicas de sono

        Returns:
            str: Dicas formatadas
        """
        return """
╔══════════════════════════════════════════════════════════════════════╗
║              OTIMIZAÇÃO DO SONO PARA HIPERTROFIA                     ║
╚══════════════════════════════════════════════════════════════════════╝

😴 SONO = CRESCIMENTO MUSCULAR

Durante o sono profundo:
• Liberação de GH (hormônio do crescimento)
• Síntese proteica muscular maximizada
• Recuperação do sistema nervoso
• Redução do cortisol (hormônio catabólico)

⚠️ Menos de 7h = crescimento comprometido!

═══════════════════════════════════════════════════════════════════════

🌙 HIGIENE DO SONO (SLEEP HYGIENE):

1️⃣  CONSISTÊNCIA:
   • Durma e acorde no mesmo horário (até fins de semana)
   • Seu corpo ama rotina!

2️⃣  AMBIENTE:
   • Quarto escuro (blackout ou máscara)
   • Temperatura fria (18-22°C ideal)
   • Sem barulhos (ou use tampões/ruído branco)
   • Colchão e travesseiro confortáveis

3️⃣  PRÉ-SONO (1-2h antes):
   • Desligue telas (luz azul prejudica melatonina)
   • Leitura física (livro/revista)
   • Meditação/respiração
   • Banho quente (resfriamento corporal pós-banho induz sono)

4️⃣  EVITE:
   • Cafeína após 14h
   • Refeições pesadas 2-3h antes de dormir
   • Álcool (prejudica sono REM)
   • Treinos intensos muito tarde (estimula demais)

5️⃣  SUPLEMENTOS (opcionais):
   • Magnésio (200-400mg antes de dormir)
   • Melatonina (1-3mg) - apenas se necessário
   ⚠️ Consulte médico antes!

═══════════════════════════════════════════════════════════════════════

⏰ META: 7-9 HORAS DE SONO DE QUALIDADE

Rastrei seu sono:
• Acordou descansado? ✅
• Acordou várias vezes? ❌ (revise ambiente/dieta)
• Sonhos vívidos? ✅ (indicador de sono REM)

═══════════════════════════════════════════════════════════════════════
"""

    def _initialize_supplement_info(self) -> str:
        """
        Inicializa informações sobre suplementação

        Returns:
            str: Informações formatadas
        """
        return """
╔══════════════════════════════════════════════════════════════════════╗
║              SUPLEMENTAÇÃO PARA HIPERTROFIA                          ║
╚══════════════════════════════════════════════════════════════════════╝

⚠️ IMPORTANTE: Suplementos são SUPORTE, não substitutos de dieta!

Prioridade: Dieta > Treino > Sono > Suplementos

═══════════════════════════════════════════════════════════════════════

🥇 TIER 1 (EVIDÊNCIA FORTE):

1. PROTEÍNA EM PÓ (Whey/Vegetal):
   ✅ Quando: Se não atinge meta de proteína via alimentos
   📊 Dose: 20-40g por shake
   💡 Melhor horário: Pós-treino ou entre refeições
   💰 Custo-benefício: ALTO

2. CREATINA MONOHIDRATADA:
   ✅ Suplemento mais estudado e eficaz!
   📊 Dose: 3-5g/dia (todo dia, mesmo em dias sem treino)
   💡 Timing: Não importa (efeito é cumulativo)
   🎯 Benefícios: +força, +volume muscular, +recuperação
   💰 Custo-benefício: MUITO ALTO
   ⚠️ Beba água! Creatina requer hidratação

═══════════════════════════════════════════════════════════════════════

🥈 TIER 2 (EVIDÊNCIA MODERADA):

3. CAFEÍNA:
   ✅ Pré-treino natural
   📊 Dose: 3-6mg por kg (ex: 70kg = 200-400mg)
   💡 Timing: 30-60min antes do treino
   ⚠️ Evite após 14h (prejudica sono)

4. BETA-ALANINA:
   ✅ Reduz fadiga muscular
   📊 Dose: 3-6g/dia
   ⚠️ Causa formigamento (normal e inofensivo)

5. MULTIVITAMÍNICO:
   ✅ Se dieta for restrita/limitada
   📊 Dose: Conforme embalagem
   💡 Não substitui alimentos nutritivos!

═══════════════════════════════════════════════════════════════════════

🥉 TIER 3 (EVIDÊNCIA FRACA/DESNECESSÁRIO PARA MAIORIA):

• BCAA: Desnecessário se consome proteína suficiente
• Glutamina: Seu corpo produz o suficiente
• HMB: Caro e evidência mista
• Testbooster naturais: Maioria não funciona

═══════════════════════════════════════════════════════════════════════

💊 RECOMENDAÇÃO MINIMALISTA (CUSTO-BENEFÍCIO):

INICIANTE:
• Foco total em dieta
• Apenas creatina (R$ 30-50/mês)

INTERMEDIÁRIO:
• Creatina (R$ 30-50/mês)
• Whey se necessário (R$ 80-150/mês)

AVANÇADO:
• Creatina + Whey + Cafeína (pré-treino simples)
• Total: R$ 150-250/mês

═══════════════════════════════════════════════════════════════════════

⚠️ AVISOS IMPORTANTES:

🚫 NÃO USE:
   • Esteroides anabolizantes sem prescrição médica
   • Produtos com substâncias não declaradas
   • Suplementos sem registro na ANVISA

✅ SEMPRE:
   • Consulte médico/nutricionista antes
   • Compre de marcas confiáveis
   • Leia rótulos (ingredientes, doses)
   • Comece com doses baixas

═══════════════════════════════════════════════════════════════════════

🎯 LEMBRE-SE:

"Suplementos complementam uma boa dieta.
 Eles não salvam uma dieta ruim!"

═══════════════════════════════════════════════════════════════════════
"""

    def get_message(self, context: str = "geral") -> str:
        """
        Retorna mensagem motivacional baseada no contexto

        Args:
            context: Contexto da mensagem

        Returns:
            str: Mensagem motivacional
        """
        messages = self.messages.get(context, self.messages["geral"])
        return random.choice(messages)

    def get_habit_strategy(self, strategy_type: str = "atomic_habits") -> str:
        """
        Retorna estratégia de formação de hábitos

        Args:
            strategy_type: Tipo de estratégia

        Returns:
            str: Estratégia formatada
        """
        return self.habit_strategies.get(strategy_type, self.habit_strategies["atomic_habits"])

    def get_sleep_tips(self) -> str:
        """
        Retorna dicas de otimização do sono

        Returns:
            str: Dicas formatadas
        """
        return self.sleep_tips

    def get_supplement_info(self) -> str:
        """
        Retorna informações sobre suplementação

        Returns:
            str: Informações formatadas
        """
        return self.supplement_info

    def get_all_contexts(self) -> List[str]:
        """
        Retorna lista de contextos disponíveis

        Returns:
            List[str]: Lista de contextos
        """
        return list(self.messages.keys())
