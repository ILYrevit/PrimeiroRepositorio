"""
Módulo de Acompanhamento de Progresso

Analisa o progresso do usuário e sugere ajustes nos planos
de treino e nutrição baseado nos resultados obtidos.
"""

from typing import Dict, List
from datetime import datetime
import json
import os
from .user_profile import UserProfile


class ProgressTracker:
    """
    Sistema de acompanhamento e análise de progresso

    Registra dados de progresso, analisa tendências e
    sugere ajustes personalizados nos planos.
    """

    def __init__(self):
        """Inicializa o rastreador de progresso"""
        self.progress_file = "data/progress_history.json"
        self._ensure_progress_file()

    def _ensure_progress_file(self):
        """Garante que o arquivo de progresso existe"""
        if not os.path.exists("data"):
            os.makedirs("data")
        if not os.path.exists(self.progress_file):
            with open(self.progress_file, 'w') as f:
                json.dump([], f)

    def register_progress(self, progress_data: Dict) -> Dict:
        """
        Registra dados de progresso

        Args:
            progress_data: Dicionário com dados de progresso

        Returns:
            Dict: Dados registrados com timestamp
        """
        # Adiciona timestamp
        progress_data['timestamp'] = datetime.now().isoformat()

        # Carrega histórico existente
        with open(self.progress_file, 'r') as f:
            history = json.load(f)

        # Adiciona novo registro
        history.append(progress_data)

        # Salva histórico atualizado
        with open(self.progress_file, 'w') as f:
            json.dump(history, f, indent=2)

        return progress_data

    def get_progress_history(self) -> List[Dict]:
        """
        Recupera o histórico de progresso

        Returns:
            List[Dict]: Lista de registros de progresso
        """
        with open(self.progress_file, 'r') as f:
            return json.load(f)

    def analyze_progress(self, user_profile: UserProfile, progress_data: Dict) -> str:
        """
        Analisa o progresso e sugere ajustes

        Args:
            user_profile: Perfil do usuário
            progress_data: Dados de progresso atual

        Returns:
            str: Análise e recomendações formatadas
        """
        # Registra o progresso
        self.register_progress(progress_data)

        # Carrega histórico
        history = self.get_progress_history()

        # Analisa tendências
        analysis = self._analyze_trends(history, user_profile)

        # Gera recomendações
        recommendations = self._generate_recommendations(analysis, user_profile)

        # Formata output
        return self._format_progress_report(progress_data, analysis, recommendations)

    def _analyze_trends(self, history: List[Dict], user_profile: UserProfile) -> Dict:
        """
        Analisa tendências no progresso

        Args:
            history: Histórico de progresso
            user_profile: Perfil do usuário

        Returns:
            Dict: Análise de tendências
        """
        if len(history) < 2:
            return {
                "peso_trend": "insuficiente_dados",
                "strength_trend": "insuficiente_dados",
                "energy_trend": "insuficiente_dados",
                "recommendation_type": "continuar"
            }

        # Pega os 2 últimos registros
        last = history[-1]
        previous = history[-2]

        # Análise de peso
        peso_atual = last.get('peso', user_profile.peso)
        peso_anterior = previous.get('peso', user_profile.peso)
        peso_change = peso_atual - peso_anterior

        # Análise de força (se disponível)
        strength_current = last.get('nivel_forca', 5)
        strength_previous = previous.get('nivel_forca', 5)
        strength_change = strength_current - strength_previous

        # Análise de energia
        energy_current = last.get('nivel_energia', 5)
        energy_previous = previous.get('nivel_energia', 5)
        energy_change = energy_current - energy_previous

        # Determina tendência de peso
        if "ganho" in user_profile.objetivo.lower():
            # Objetivo: ganhar peso
            if peso_change > 0.5:
                peso_trend = "excelente"  # Ganho adequado
            elif peso_change > 0:
                peso_trend = "lento"  # Ganho muito lento
            else:
                peso_trend = "estagnado"  # Sem ganho
        elif "perda" in user_profile.objetivo.lower():
            # Objetivo: perder peso
            if peso_change < -0.5:
                peso_trend = "excelente"  # Perda adequada
            elif peso_change < 0:
                peso_trend = "lento"  # Perda muito lenta
            else:
                peso_trend = "estagnado"  # Sem perda
        else:
            # Recomposição
            peso_trend = "manutencao"

        # Determina tendência de força
        if strength_change > 0:
            strength_trend = "aumentando"
        elif strength_change < 0:
            strength_trend = "diminuindo"
        else:
            strength_trend = "estavel"

        # Determina tendência de energia
        if energy_change > 0:
            energy_trend = "melhorando"
        elif energy_change < 0:
            energy_trend = "piorando"
        else:
            energy_trend = "estavel"

        # Determina tipo de recomendação
        recommendation_type = self._determine_recommendation_type(
            peso_trend, strength_trend, energy_trend, user_profile
        )

        return {
            "peso_trend": peso_trend,
            "peso_change": peso_change,
            "strength_trend": strength_trend,
            "strength_change": strength_change,
            "energy_trend": energy_trend,
            "energy_change": energy_change,
            "recommendation_type": recommendation_type
        }

    def _determine_recommendation_type(
        self, peso_trend: str, strength_trend: str, energy_trend: str, user_profile: UserProfile
    ) -> str:
        """
        Determina o tipo de recomendação baseado nas tendências

        Args:
            peso_trend: Tendência de peso
            strength_trend: Tendência de força
            energy_trend: Tendência de energia
            user_profile: Perfil do usuário

        Returns:
            str: Tipo de recomendação
        """
        # Se força está diminuindo e energia baixa = overtraining ou déficit muito grande
        if strength_trend == "diminuindo" and energy_trend == "piorando":
            return "reduzir_volume"

        # Se peso está estagnado no objetivo de ganho
        if peso_trend == "estagnado" and "ganho" in user_profile.objetivo.lower():
            return "aumentar_calorias"

        # Se peso está estagnado no objetivo de perda
        if peso_trend == "estagnado" and "perda" in user_profile.objetivo.lower():
            return "reduzir_calorias"

        # Se progresso está lento mas consistente
        if peso_trend == "lento":
            return "aumentar_levemente"

        # Se tudo está indo bem
        if peso_trend == "excelente" and strength_trend != "diminuindo":
            return "continuar"

        # Padrão
        return "ajustar_intensidade"

    def _generate_recommendations(self, analysis: Dict, user_profile: UserProfile) -> List[str]:
        """
        Gera recomendações específicas baseadas na análise

        Args:
            analysis: Análise de tendências
            user_profile: Perfil do usuário

        Returns:
            List[str]: Lista de recomendações
        """
        recommendations = []
        rec_type = analysis.get("recommendation_type", "continuar")

        if rec_type == "continuar":
            recommendations.append("✅ Excelente progresso! Continue com o plano atual.")
            recommendations.append("📊 Seus indicadores estão na direção certa.")
            recommendations.append("💪 Mantenha a consistência nos treinos e na dieta.")

        elif rec_type == "aumentar_calorias":
            recommendations.append("📈 AJUSTE NUTRICIONAL: Aumente 200-300 kcal/dia")
            recommendations.append("   → Adicione principalmente carboidratos")
            recommendations.append("   → Exemplo: +1 batata-doce média ou +1 xícara arroz")
            recommendations.append("   → Monitore peso semanalmente")

        elif rec_type == "reduzir_calorias":
            recommendations.append("📉 AJUSTE NUTRICIONAL: Reduza 200-300 kcal/dia")
            recommendations.append("   → Reduza principalmente carboidratos")
            recommendations.append("   → Mantenha proteína alta")
            recommendations.append("   → Monitore energia e força")

        elif rec_type == "reduzir_volume":
            recommendations.append("⚠️ SINAIS DE OVERTRAINING DETECTADOS")
            recommendations.append("🛑 AJUSTE NO TREINO: Reduza volume em 20-30%")
            recommendations.append("   → Reduza 1-2 séries por exercício OU")
            recommendations.append("   → Tire 1 dia extra de descanso")
            recommendations.append("😴 Priorize sono (8h mínimo)")
            recommendations.append("🍽️ Verifique se está comendo suficiente")

        elif rec_type == "aumentar_levemente":
            recommendations.append("📊 Progresso lento mas consistente")
            recommendations.append("💪 AJUSTE NO TREINO: Aumente carga em 2.5-5kg")
            recommendations.append("   → Nos exercícios que se sente confortável")
            recommendations.append("📈 AJUSTE NUTRICIONAL: +100-200 kcal/dia")

        elif rec_type == "ajustar_intensidade":
            recommendations.append("🔄 AJUSTE NA INTENSIDADE:")
            recommendations.append("   → Varie a faixa de repetições")
            recommendations.append("   → Experimente técnicas avançadas (drop sets, rest-pause)")
            recommendations.append("   → Aumente o tempo sob tensão")

        # Recomendações gerais sempre aplicáveis
        recommendations.append("\n📝 MONITORAMENTO CONTÍNUO:")
        recommendations.append("   • Tire fotos semanais (mesma pose, luz)")
        recommendations.append("   • Anote cargas e repetições de cada treino")
        recommendations.append("   • Monitore qualidade do sono")
        recommendations.append("   • Escute seu corpo (dores vs. desconforto)")

        return recommendations

    def _format_progress_report(
        self, progress_data: Dict, analysis: Dict, recommendations: List[str]
    ) -> str:
        """
        Formata o relatório de progresso

        Args:
            progress_data: Dados de progresso atual
            analysis: Análise de tendências
            recommendations: Lista de recomendações

        Returns:
            str: Relatório formatado
        """
        # Emojis de tendência
        trend_emojis = {
            "aumentando": "📈",
            "diminuindo": "📉",
            "estavel": "➡️",
            "melhorando": "🔋⬆️",
            "piorando": "🔋⬇️",
            "excelente": "✅",
            "lento": "🐌",
            "estagnado": "⏸️",
            "manutencao": "➡️",
            "insuficiente_dados": "❓"
        }

        peso_emoji = trend_emojis.get(analysis.get("peso_trend", ""), "")
        strength_emoji = trend_emojis.get(analysis.get("strength_trend", ""), "")
        energy_emoji = trend_emojis.get(analysis.get("energy_trend", ""), "")

        output = f"""
╔══════════════════════════════════════════════════════════════════════╗
║              ANÁLISE DE PROGRESSO - HCP                              ║
╚══════════════════════════════════════════════════════════════════════╝

📅 DATA: {datetime.now().strftime("%d/%m/%Y %H:%M")}

═══════════════════════════════════════════════════════════════════════

📊 DADOS REGISTRADOS:

⚖️  Peso: {progress_data.get('peso', 'N/A')} kg
💪 Nível de Força (1-10): {progress_data.get('nivel_forca', 'N/A')}
🔋 Nível de Energia (1-10): {progress_data.get('nivel_energia', 'N/A')}
😴 Qualidade do Sono (1-10): {progress_data.get('qualidade_sono', 'N/A')}
🍽️ Aderência à Dieta (1-10): {progress_data.get('aderencia_dieta', 'N/A')}

📝 Observações: {progress_data.get('observacoes', 'Nenhuma')}

═══════════════════════════════════════════════════════════════════════

📈 ANÁLISE DE TENDÊNCIAS:

{peso_emoji} PESO: {analysis['peso_trend'].upper()}
   → Variação: {analysis.get('peso_change', 0):+.2f} kg

{strength_emoji} FORÇA: {analysis['strength_trend'].upper()}
   → Variação: {analysis.get('strength_change', 0):+.1f}

{energy_emoji} ENERGIA: {analysis['energy_trend'].upper()}
   → Variação: {analysis.get('energy_change', 0):+.1f}

═══════════════════════════════════════════════════════════════════════

💡 RECOMENDAÇÕES PERSONALIZADAS:

"""

        for rec in recommendations:
            output += rec + "\n"

        output += """
═══════════════════════════════════════════════════════════════════════

⏭️  PRÓXIMOS PASSOS:

1. Implemente os ajustes recomendados
2. Continue registrando progresso semanalmente
3. Reavalie em 7-14 dias
4. Se tiver dúvidas, consulte o menu de ajuda

═══════════════════════════════════════════════════════════════════════
"""

        return output

    def collect_progress_interactive(self) -> Dict:
        """
        Coleta dados de progresso de forma interativa

        Returns:
            Dict: Dados de progresso coletados
        """
        print("\n" + "="*70)
        print("REGISTRO DE PROGRESSO SEMANAL")
        print("="*70 + "\n")

        peso = float(input("⚖️  Peso atual (kg): ").strip())

        print("\n💪 Como está sua FORÇA nos treinos? (1-10)")
        print("   1 = Muito fraco, não consigo completar treinos")
        print("   10 = Muito forte, quebrando recordes pessoais")
        nivel_forca = int(input("Escolha (1-10): ").strip())

        print("\n🔋 Como está seu NÍVEL DE ENERGIA? (1-10)")
        print("   1 = Exausto, sem energia")
        print("   10 = Energizado o dia todo")
        nivel_energia = int(input("Escolha (1-10): ").strip())

        print("\n😴 Como está sua QUALIDADE DO SONO? (1-10)")
        print("   1 = Péssima, não durmo bem")
        print("   10 = Excelente, durmo profundamente")
        qualidade_sono = int(input("Escolha (1-10): ").strip())

        print("\n🍽️ Como está sua ADERÊNCIA À DIETA? (1-10)")
        print("   1 = Não estou seguindo")
        print("   10 = Seguindo 100%")
        aderencia_dieta = int(input("Escolha (1-10): ").strip())

        observacoes = input("\n📝 Observações adicionais (opcional): ").strip()

        return {
            "peso": peso,
            "nivel_forca": nivel_forca,
            "nivel_energia": nivel_energia,
            "qualidade_sono": qualidade_sono,
            "aderencia_dieta": aderencia_dieta,
            "observacoes": observacoes or "Nenhuma"
        }
