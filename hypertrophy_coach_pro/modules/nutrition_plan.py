"""
Módulo de Planejamento Nutricional

Calcula necessidades calóricas e distribuição de macronutrientes
baseados no objetivo, composição corporal e nível de atividade do usuário.
"""

from typing import Dict, Tuple
from .user_profile import UserProfile


class NutritionCalculator:
    """
    Calculadora de planos nutricionais personalizados

    Utiliza fórmulas científicas para calcular TMB, TDEE e
    distribuição ideal de macronutrientes para hipertrofia.
    """

    def __init__(self):
        """Inicializa a calculadora nutricional"""
        self.activity_multipliers = {
            "Sedentário": 1.2,
            "Levemente ativo": 1.375,
            "Moderadamente ativo": 1.55,
            "Muito ativo": 1.725
        }

    def calculate_nutrition(self, user_profile: UserProfile) -> str:
        """
        Calcula o plano nutricional completo

        Args:
            user_profile: Perfil do usuário

        Returns:
            str: Plano nutricional formatado
        """
        # Calcula TMB (Taxa Metabólica Basal)
        tmb = self._calculate_bmr(user_profile)

        # Calcula TDEE (Total Daily Energy Expenditure)
        tdee = self._calculate_tdee(tmb, user_profile)

        # Ajusta calorias baseado no objetivo
        target_calories = self._adjust_calories_for_goal(tdee, user_profile)

        # Calcula macronutrientes
        macros = self._calculate_macros(target_calories, user_profile)

        # Formata e retorna
        return self._format_nutrition_plan(
            user_profile, tmb, tdee, target_calories, macros
        )

    def _calculate_bmr(self, user_profile: UserProfile) -> int:
        """
        Calcula a Taxa Metabólica Basal usando a fórmula de Mifflin-St Jeor

        Args:
            user_profile: Perfil do usuário

        Returns:
            int: TMB em calorias
        """
        # Fórmula de Mifflin-St Jeor (assumindo sexo masculino como padrão)
        # Para homens: TMB = (10 × peso) + (6.25 × altura) - (5 × idade) + 5
        # Para mulheres: TMB = (10 × peso) + (6.25 × altura) - (5 × idade) - 161

        # Usando fórmula masculina como padrão (pode ser ajustado)
        bmr = (10 * user_profile.peso) + (6.25 * user_profile.altura) - (5 * user_profile.idade) + 5

        return int(bmr)

    def _calculate_tdee(self, bmr: int, user_profile: UserProfile) -> int:
        """
        Calcula o TDEE (gasto calórico total diário)

        Args:
            bmr: Taxa metabólica basal
            user_profile: Perfil do usuário

        Returns:
            int: TDEE em calorias
        """
        activity_multiplier = self.activity_multipliers.get(
            user_profile.nivel_atividade_diaria,
            1.2
        )

        # Ajuste adicional para dias de treino
        training_adjustment = 1 + (user_profile.dias_treino_semana * 0.05)

        tdee = bmr * activity_multiplier * training_adjustment

        return int(tdee)

    def _adjust_calories_for_goal(self, tdee: int, user_profile: UserProfile) -> int:
        """
        Ajusta calorias baseado no objetivo

        Args:
            tdee: Gasto calórico total
            user_profile: Perfil do usuário

        Returns:
            int: Calorias alvo
        """
        if "ganho" in user_profile.objetivo.lower() or "massa" in user_profile.objetivo.lower():
            # Superávit calórico para ganho de massa
            # Ectomorfo: +500 cal
            # Mesomorfo: +300 cal
            # Endomorfo: +200 cal
            surplus = {
                "Ectomorfo": 500,
                "Mesomorfo": 300,
                "Endomorfo": 200
            }
            adjustment = surplus.get(user_profile.biotipo, 300)
            return tdee + adjustment

        elif "perda" in user_profile.objetivo.lower() or "gordura" in user_profile.objetivo.lower():
            # Déficit calórico para perda de gordura
            # Déficit moderado de 300-500 cal
            deficit = 400
            return tdee - deficit

        else:  # Recomposição corporal
            # Manutenção ou leve superávit
            return tdee + 100

    def _calculate_macros(self, calories: int, user_profile: UserProfile) -> Dict:
        """
        Calcula distribuição de macronutrientes

        Args:
            calories: Calorias alvo
            user_profile: Perfil do usuário

        Returns:
            Dict: Distribuição de macros em gramas e percentuais
        """
        # PROTEÍNA: 1.8-2.2g por kg de peso corporal (foco hipertrofia)
        if user_profile.nivel_experiencia == "Iniciante":
            protein_per_kg = 1.8
        elif user_profile.nivel_experiencia == "Intermediário":
            protein_per_kg = 2.0
        else:  # Avançado
            protein_per_kg = 2.2

        protein_g = int(user_profile.peso * protein_per_kg)
        protein_cal = protein_g * 4  # 4 cal por grama de proteína

        # GORDURA: 20-30% das calorias totais
        fat_percentage = 0.25  # 25% como padrão
        fat_cal = int(calories * fat_percentage)
        fat_g = int(fat_cal / 9)  # 9 cal por grama de gordura

        # CARBOIDRATOS: Resto das calorias
        carb_cal = calories - protein_cal - fat_cal
        carb_g = int(carb_cal / 4)  # 4 cal por grama de carboidrato

        return {
            "proteina": {
                "gramas": protein_g,
                "calorias": protein_cal,
                "percentual": int((protein_cal / calories) * 100)
            },
            "carboidrato": {
                "gramas": carb_g,
                "calorias": carb_cal,
                "percentual": int((carb_cal / calories) * 100)
            },
            "gordura": {
                "gramas": fat_g,
                "calorias": fat_cal,
                "percentual": int((fat_cal / calories) * 100)
            }
        }

    def _format_nutrition_plan(
        self,
        user_profile: UserProfile,
        tmb: int,
        tdee: int,
        target_calories: int,
        macros: Dict
    ) -> str:
        """
        Formata o plano nutricional para exibição

        Args:
            user_profile: Perfil do usuário
            tmb: Taxa metabólica basal
            tdee: Gasto calórico total
            target_calories: Calorias alvo
            macros: Distribuição de macronutrientes

        Returns:
            str: Plano formatado
        """
        calorie_difference = target_calories - tdee
        difference_type = "SUPERÁVIT" if calorie_difference > 0 else "DÉFICIT" if calorie_difference < 0 else "MANUTENÇÃO"

        output = f"""
╔══════════════════════════════════════════════════════════════════════╗
║            PLANO NUTRICIONAL PERSONALIZADO - HCP                     ║
╚══════════════════════════════════════════════════════════════════════╝

👤 ATLETA: {user_profile.nome}
🎯 OBJETIVO: {user_profile.objetivo}
🧬 BIOTIPO: {user_profile.biotipo}
⚖️  PESO ATUAL: {user_profile.peso} kg
💪 MASSA MAGRA: {user_profile.massa_magra} kg

═══════════════════════════════════════════════════════════════════════

📊 CÁLCULOS ENERGÉTICOS:

🔥 TMB (Taxa Metabólica Basal):     {tmb:,} kcal/dia
   → Energia necessária em repouso total

⚡ TDEE (Gasto Calórico Total):     {tdee:,} kcal/dia
   → Incluindo atividades diárias + treinos

🎯 CALORIAS ALVO:                   {target_calories:,} kcal/dia
   → {difference_type} de {abs(calorie_difference)} kcal

═══════════════════════════════════════════════════════════════════════

🍽️  DISTRIBUIÇÃO DE MACRONUTRIENTES:

🥩 PROTEÍNA:
   → {macros['proteina']['gramas']}g por dia ({macros['proteina']['percentual']}%)
   → {macros['proteina']['calorias']} kcal
   → {round(macros['proteina']['gramas'] / user_profile.peso, 2)}g por kg de peso

🍚 CARBOIDRATOS:
   → {macros['carboidrato']['gramas']}g por dia ({macros['carboidrato']['percentual']}%)
   → {macros['carboidrato']['calorias']} kcal

🥑 GORDURAS:
   → {macros['gordura']['gramas']}g por dia ({macros['gordura']['percentual']}%)
   → {macros['gordura']['calorias']} kcal

═══════════════════════════════════════════════════════════════════════

🍴 DISTRIBUIÇÃO SUGERIDA DE REFEIÇÕES:

{self._get_meal_timing(macros, user_profile)}

═══════════════════════════════════════════════════════════════════════

💡 DICAS NUTRICIONAIS PARA HIPERTROFIA:

1️⃣  TIMING DE PROTEÍNA:
   • Distribua proteína em 4-6 refeições (ideal: ~30-40g por refeição)
   • Consuma proteína 1-2h antes do treino
   • Janela anabólica pós-treino: 30min-2h após (não é crítico, mas ajuda)

2️⃣  HIDRATAÇÃO:
   • Mínimo: 35ml × seu peso em kg = {int(35 * user_profile.peso)}ml/dia
   • Durante treino: +500-1000ml
   • Urina clara/amarelo claro = bem hidratado

3️⃣  QUALIDADE DOS ALIMENTOS:
   • Priorize alimentos integrais e minimamente processados
   • 80% da dieta: alimentos nutritivos
   • 20% da dieta: alimentos que você gosta (flexibilidade)

4️⃣  SUPLEMENTAÇÃO (OPCIONAL):
   • Whey Protein: Se não atingir proteína via alimentos
   • Creatina: 3-5g/dia (comprovado cientificamente)
   • Multivitamínico: Se dieta for restrita
   ⚠️  Consulte nutricionista antes de suplementar

5️⃣  MONITORAMENTO:
   • Pese-se 3-4x por semana (mesmo horário, em jejum)
   • Tire fotos semanais (mesma luz, posição)
   • Ajuste calorias se não ver progresso em 2-3 semanas

═══════════════════════════════════════════════════════════════════════

🥗 FONTES ALIMENTARES RECOMENDADAS:

PROTEÍNAS ({macros['proteina']['gramas']}g/dia):
• Carnes magras: Frango, peixe, carne bovina magra
• Ovos: Inteiros (contêm todos aminoácidos essenciais)
• Laticínios: Iogurte grego, queijo cottage, leite
• Vegetais: Feijão, lentilha, grão-de-bico (para vegetarianos)

CARBOIDRATOS ({macros['carboidrato']['gramas']}g/dia):
• Complexos: Arroz integral, batata-doce, aveia, quinoa
• Frutas: Banana, maçã, frutas vermelhas
• Vegetais: Brócolis, espinafre, cenoura (fibras + micronutrientes)

GORDURAS SAUDÁVEIS ({macros['gordura']['gramas']}g/dia):
• Abacate, azeite de oliva, castanhas, amêndoas
• Peixes gordos: Salmão, sardinha (ômega-3)
• Sementes: Chia, linhaça

═══════════════════════════════════════════════════════════════════════

⚠️  AVISOS IMPORTANTES:

• Este plano é educacional e baseado em cálculos padrão
• CONSULTE UM NUTRICIONISTA para orientação personalizada
• Pessoas com condições médicas precisam de acompanhamento profissional
• Ajuste as quantidades conforme sua resposta individual
• A consistência é mais importante que a perfeição

═══════════════════════════════════════════════════════════════════════
"""
        return output

    def _get_meal_timing(self, macros: Dict, user_profile: UserProfile) -> str:
        """
        Gera sugestão de timing de refeições

        Args:
            macros: Macronutrientes calculados
            user_profile: Perfil do usuário

        Returns:
            str: Timing formatado
        """
        # Divide proteína em 4-5 refeições
        protein_per_meal = int(macros['proteina']['gramas'] / 4)
        carb_per_meal = int(macros['carboidrato']['gramas'] / 4)
        fat_per_meal = int(macros['gordura']['gramas'] / 4)

        return f"""
📅 EXEMPLO DE DISTRIBUIÇÃO (4 refeições):

CAFÉ DA MANHÃ (7h):
   • Proteína: ~{protein_per_meal}g
   • Carboidrato: ~{carb_per_meal}g
   • Gordura: ~{fat_per_meal}g
   Exemplo: Ovos + aveia + frutas + pasta de amendoim

ALMOÇO (12h):
   • Proteína: ~{protein_per_meal}g
   • Carboidrato: ~{carb_per_meal}g
   • Gordura: ~{fat_per_meal}g
   Exemplo: Frango/peixe + arroz integral + vegetais + azeite

PRÉ-TREINO (2h antes - ~16h):
   • Proteína: ~{int(protein_per_meal * 0.8)}g
   • Carboidrato: ~{int(carb_per_meal * 1.2)}g (energia para treino)
   • Gordura: ~{int(fat_per_meal * 0.5)}g (baixa gordura pré-treino)
   Exemplo: Frango + batata-doce

PÓS-TREINO/JANTAR (19h):
   • Proteína: ~{int(protein_per_meal * 1.2)}g (recuperação)
   • Carboidrato: ~{int(carb_per_meal * 0.8)}g
   • Gordura: ~{int(fat_per_meal * 1.5)}g
   Exemplo: Carne + arroz + salada + abacate

OPCIONAL - Lanche Noturno (caso sinta fome):
   • Proteína: ~20-30g (caseína de digestão lenta)
   Exemplo: Iogurte grego ou queijo cottage
"""
