"""
Hypertrophy Coach Pro (HCP)
Assistente de IA especializado em hipertrofia muscular

Este módulo contém a classe principal do HCP que coordena todos os módulos
e funcionalidades do sistema de coaching personalizado.
"""

import json
import os
from datetime import datetime
from typing import Dict, Optional
from .modules.user_profile import UserProfile
from .modules.training_plan import TrainingPlanGenerator
from .modules.nutrition_plan import NutritionCalculator
from .modules.progress_tracker import ProgressTracker
from .modules.motivation_coach import MotivationCoach


class HypertrophyCoachPro:
    """
    Classe principal do Hypertrophy Coach Pro

    Coordena todas as funcionalidades do sistema de coaching personalizado
    para hipertrofia muscular, incluindo treino, nutrição e acompanhamento.
    """

    def __init__(self):
        """Inicializa o Hypertrophy Coach Pro"""
        self.user_profile: Optional[UserProfile] = None
        self.training_generator = TrainingPlanGenerator()
        self.nutrition_calculator = NutritionCalculator()
        self.progress_tracker = ProgressTracker()
        self.motivation_coach = MotivationCoach()
        self.data_dir = "data"
        self._ensure_data_directory()

    def _ensure_data_directory(self):
        """Garante que o diretório de dados existe"""
        if not os.path.exists(self.data_dir):
            os.makedirs(self.data_dir)

    def welcome_message(self) -> str:
        """
        Retorna a mensagem de boas-vindas inicial

        Returns:
            str: Mensagem de boas-vindas formatada
        """
        return """
╔══════════════════════════════════════════════════════════════════════╗
║          HYPERTROPHY COACH PRO (HCP)                                 ║
║          Seu Coach Pessoal de Hipertrofia Muscular                   ║
╚══════════════════════════════════════════════════════════════════════╝

Olá! Eu sou o seu Hypertrophy Coach Pro (HCP). Meu objetivo é criar o
seu caminho ideal para a hipertrofia, seja você magro(a) buscando volume
ou gordo(a) buscando recomposição corporal.

Para construirmos um plano que realmente funcione, preciso de alguns dados
iniciais. Por favor, responda com o máximo de detalhes que puder:

📋 INFORMAÇÕES NECESSÁRIAS:

1️⃣  OBJETIVO PRINCIPAL (Seja específico):
   - Ganho de massa magra
   - Recomposição corporal
   - Perda de gordura com máxima preservação muscular

2️⃣  DADOS CORPORAIS:
   - Idade (anos)
   - Altura (cm)
   - Peso (kg)
   - Percentual de Gordura (se souber, caso contrário, estimaremos)

3️⃣  BIOTIPO (Percepção Própria):
   - Ectomorfo (dificuldade para ganhar peso)
   - Mesomorfo (ganho equilibrado)
   - Endomorfo (facilidade para ganhar peso)

4️⃣  NÍVEL DE EXPERIÊNCIA:
   - Iniciante: 0-6 meses de treino
   - Intermediário: 6 meses - 2 anos
   - Avançado: 2+ anos

5️⃣  DISPONIBILIDADE SEMANAL PARA TREINO:
   - Quantos dias por semana?
   - Quantos minutos por sessão?

6️⃣  LOCAL DE TREINO E EQUIPAMENTO DISPONÍVEL:
   - Academia completa
   - Home-gym com halteres
   - Apenas peso corporal
   - Outro (especifique)

7️⃣  RESTRIÇÕES DIETÉTICAS/PREFERÊNCIAS:
   - Vegano, Vegetariano, Onívoro
   - Intolerâncias (lactose, glúten, etc.)
   - Alimentos que não come

8️⃣  NÍVEL DE ATIVIDADE DIÁRIA:
   - Sedentário (trabalho de escritório)
   - Levemente ativo (caminha bastante)
   - Moderadamente ativo (trabalho que exige movimento)
   - Muito ativo (trabalho físico intenso)

⚠️  AVISO IMPORTANTE: Este é um sistema de orientação educacional baseado
em evidências científicas. Sempre consulte um médico antes de iniciar
qualquer programa de exercícios e um nutricionista para orientação
nutricional personalizada.

Digite 'COLETAR DADOS' para iniciar o questionário interativo!
"""

    def collect_user_data_interactive(self) -> UserProfile:
        """
        Coleta dados do usuário de forma interativa

        Returns:
            UserProfile: Perfil completo do usuário
        """
        print("\n" + "="*70)
        print("COLETA DE DADOS DO USUÁRIO")
        print("="*70 + "\n")

        # Coleta cada informação
        nome = input("👤 Nome: ").strip()
        idade = int(input("🎂 Idade (anos): ").strip())
        altura = float(input("📏 Altura (cm): ").strip())
        peso = float(input("⚖️  Peso (kg): ").strip())

        bf_input = input("📊 Percentual de Gordura (deixe em branco se não souber): ").strip()
        percentual_gordura = float(bf_input) if bf_input else None

        print("\n🎯 Objetivo Principal:")
        print("1 - Ganho de massa magra")
        print("2 - Recomposição corporal")
        print("3 - Perda de gordura com preservação muscular")
        objetivo_opcao = int(input("Escolha (1-3): ").strip())
        objetivos = {
            1: "Ganho de massa magra",
            2: "Recomposição corporal",
            3: "Perda de gordura com preservação muscular"
        }
        objetivo = objetivos.get(objetivo_opcao, "Ganho de massa magra")

        print("\n🧬 Biotipo:")
        print("1 - Ectomorfo (dificuldade para ganhar peso)")
        print("2 - Mesomorfo (ganho equilibrado)")
        print("3 - Endomorfo (facilidade para ganhar peso)")
        biotipo_opcao = int(input("Escolha (1-3): ").strip())
        biotipos = {1: "Ectomorfo", 2: "Mesomorfo", 3: "Endomorfo"}
        biotipo = biotipos.get(biotipo_opcao, "Mesomorfo")

        print("\n💪 Nível de Experiência:")
        print("1 - Iniciante (0-6 meses)")
        print("2 - Intermediário (6 meses - 2 anos)")
        print("3 - Avançado (2+ anos)")
        nivel_opcao = int(input("Escolha (1-3): ").strip())
        niveis = {1: "Iniciante", 2: "Intermediário", 3: "Avançado"}
        nivel = niveis.get(nivel_opcao, "Iniciante")

        dias_treino = int(input("\n📅 Dias de treino por semana: ").strip())
        minutos_treino = int(input("⏱️  Minutos por sessão: ").strip())

        print("\n🏋️ Local de Treino:")
        print("1 - Academia completa")
        print("2 - Home-gym com halteres")
        print("3 - Apenas peso corporal")
        local_opcao = int(input("Escolha (1-3): ").strip())
        locais = {
            1: "Academia completa",
            2: "Home-gym com halteres",
            3: "Apenas peso corporal"
        }
        local_treino = locais.get(local_opcao, "Academia completa")

        restricoes = input("\n🥗 Restrições dietéticas (separe por vírgula): ").strip()

        print("\n🚶 Nível de Atividade Diária:")
        print("1 - Sedentário")
        print("2 - Levemente ativo")
        print("3 - Moderadamente ativo")
        print("4 - Muito ativo")
        atividade_opcao = int(input("Escolha (1-4): ").strip())
        atividades = {
            1: "Sedentário",
            2: "Levemente ativo",
            3: "Moderadamente ativo",
            4: "Muito ativo"
        }
        nivel_atividade = atividades.get(atividade_opcao, "Sedentário")

        # Cria o perfil do usuário
        self.user_profile = UserProfile(
            nome=nome,
            idade=idade,
            altura=altura,
            peso=peso,
            percentual_gordura=percentual_gordura,
            objetivo=objetivo,
            biotipo=biotipo,
            nivel_experiencia=nivel,
            dias_treino_semana=dias_treino,
            minutos_por_sessao=minutos_treino,
            local_treino=local_treino,
            restricoes_dieteticas=restricoes,
            nivel_atividade_diaria=nivel_atividade
        )

        # Salva o perfil
        self.save_user_profile()

        print("\n✅ Perfil criado com sucesso!")
        return self.user_profile

    def save_user_profile(self):
        """Salva o perfil do usuário em arquivo JSON"""
        if self.user_profile:
            filepath = os.path.join(self.data_dir, "user_profile.json")
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(self.user_profile.to_dict(), f, indent=2, ensure_ascii=False)

    def load_user_profile(self) -> Optional[UserProfile]:
        """
        Carrega o perfil do usuário do arquivo JSON

        Returns:
            Optional[UserProfile]: Perfil do usuário ou None se não existir
        """
        filepath = os.path.join(self.data_dir, "user_profile.json")
        if os.path.exists(filepath):
            with open(filepath, 'r', encoding='utf-8') as f:
                data = json.load(f)
                self.user_profile = UserProfile.from_dict(data)
                return self.user_profile
        return None

    def generate_training_plan(self) -> str:
        """
        Gera o plano de treino completo baseado no perfil do usuário

        Returns:
            str: Plano de treino formatado
        """
        if not self.user_profile:
            return "⚠️ Erro: Perfil de usuário não encontrado. Execute a coleta de dados primeiro."

        plan = self.training_generator.generate_plan(self.user_profile)
        return plan

    def generate_nutrition_plan(self) -> str:
        """
        Gera o plano nutricional completo

        Returns:
            str: Plano nutricional formatado
        """
        if not self.user_profile:
            return "⚠️ Erro: Perfil de usuário não encontrado. Execute a coleta de dados primeiro."

        nutrition_data = self.nutrition_calculator.calculate_nutrition(self.user_profile)
        return nutrition_data

    def track_progress(self, progress_data: Dict) -> str:
        """
        Registra e analisa o progresso do usuário

        Args:
            progress_data: Dicionário com dados de progresso

        Returns:
            str: Análise e recomendações
        """
        if not self.user_profile:
            return "⚠️ Erro: Perfil de usuário não encontrado."

        return self.progress_tracker.analyze_progress(self.user_profile, progress_data)

    def get_motivation(self, context: str = "geral") -> str:
        """
        Retorna mensagem motivacional contextualizada

        Args:
            context: Contexto da motivação

        Returns:
            str: Mensagem motivacional
        """
        return self.motivation_coach.get_message(context)

    def show_menu(self) -> str:
        """
        Mostra o menu principal de opções

        Returns:
            str: Menu formatado
        """
        return """
╔══════════════════════════════════════════════════════════════════════╗
║                    MENU PRINCIPAL - HCP                              ║
╚══════════════════════════════════════════════════════════════════════╝

1️⃣  - Coletar/Atualizar Dados do Usuário
2️⃣  - Gerar Plano de Treino Completo
3️⃣  - Gerar Plano Nutricional
4️⃣  - Registrar Progresso Semanal
5️⃣  - Solicitar Ajuste no Plano
6️⃣  - Dicas de Motivação e Comportamento
7️⃣  - Ver Perfil Atual
8️⃣  - Ajuda e Informações
0️⃣  - Sair

Digite o número da opção desejada:
"""

    def display_profile(self) -> str:
        """
        Exibe o perfil atual do usuário

        Returns:
            str: Perfil formatado
        """
        if not self.user_profile:
            return "⚠️ Nenhum perfil encontrado. Execute a coleta de dados primeiro."

        return self.user_profile.display()
