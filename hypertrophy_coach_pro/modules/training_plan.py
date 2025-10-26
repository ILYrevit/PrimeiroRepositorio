"""
Módulo de Geração de Plano de Treino

Gera planos de treino personalizados baseados no perfil do usuário,
aplicando os princípios da hipertrofia muscular e sobrecarga progressiva.
"""

from typing import Dict, List
from .user_profile import UserProfile


class TrainingPlanGenerator:
    """
    Gerador de planos de treino personalizados

    Cria programas de treino completos baseados em evidências científicas
    para hipertrofia muscular, adaptados ao nível e objetivos do usuário.
    """

    def __init__(self):
        """Inicializa o gerador de planos de treino"""
        self.exercise_database = self._initialize_exercise_database()

    def _initialize_exercise_database(self) -> Dict:
        """
        Inicializa o banco de dados de exercícios

        Returns:
            Dict: Banco de dados de exercícios organizados por grupo muscular
        """
        return {
            "peito": {
                "academia": [
                    "Supino Reto com Barra",
                    "Supino Inclinado com Halteres",
                    "Crucifixo Inclinado",
                    "Supino Declinado",
                    "Crossover",
                    "Flexão de Braço (peso corporal)"
                ],
                "home": [
                    "Flexão de Braço",
                    "Flexão Declinada",
                    "Flexão com Halteres",
                    "Flexão Diamante"
                ]
            },
            "costas": {
                "academia": [
                    "Barra Fixa",
                    "Puxada Frontal",
                    "Remada Curvada com Barra",
                    "Remada Unilateral com Halter",
                    "Pulldown",
                    "Remada Baixa"
                ],
                "home": [
                    "Barra Fixa (se tiver barra)",
                    "Remada com Halteres",
                    "Remada Invertida",
                    "Superman"
                ]
            },
            "pernas": {
                "academia": [
                    "Agachamento Livre",
                    "Leg Press 45°",
                    "Cadeira Extensora",
                    "Mesa Flexora",
                    "Stiff",
                    "Elevação Pélvica",
                    "Panturrilha em Pé",
                    "Agachamento Búlgaro"
                ],
                "home": [
                    "Agachamento Livre",
                    "Agachamento Búlgaro",
                    "Afundo",
                    "Stiff com Halteres",
                    "Elevação Pélvica",
                    "Panturrilha Unilateral"
                ]
            },
            "ombros": {
                "academia": [
                    "Desenvolvimento com Barra",
                    "Desenvolvimento com Halteres",
                    "Elevação Lateral",
                    "Elevação Frontal",
                    "Remada Alta",
                    "Crucifixo Inverso"
                ],
                "home": [
                    "Desenvolvimento com Halteres",
                    "Elevação Lateral",
                    "Elevação Frontal",
                    "Remada Alta com Halteres"
                ]
            },
            "biceps": {
                "academia": [
                    "Rosca Direta com Barra",
                    "Rosca Alternada com Halteres",
                    "Rosca Scott",
                    "Rosca Martelo",
                    "Rosca Concentrada"
                ],
                "home": [
                    "Rosca Direta com Halteres",
                    "Rosca Alternada",
                    "Rosca Martelo",
                    "Rosca Concentrada"
                ]
            },
            "triceps": {
                "academia": [
                    "Tríceps Testa com Barra",
                    "Tríceps Corda",
                    "Mergulho em Paralelas",
                    "Tríceps Coice",
                    "Tríceps Francês"
                ],
                "home": [
                    "Flexão Diamante",
                    "Tríceps Francês com Halter",
                    "Tríceps Coice",
                    "Mergulho no Banco"
                ]
            }
        }

    def generate_plan(self, user_profile: UserProfile) -> str:
        """
        Gera o plano de treino completo baseado no perfil do usuário

        Args:
            user_profile: Perfil do usuário

        Returns:
            str: Plano de treino formatado
        """
        # Determina o tipo de divisão baseado nos dias disponíveis
        split_type = self._determine_split(user_profile.dias_treino_semana)

        # Gera o programa baseado no split
        program = self._generate_program(user_profile, split_type)

        # Formata o output
        return self._format_training_plan(user_profile, split_type, program)

    def _determine_split(self, dias_semana: int) -> str:
        """
        Determina o tipo de divisão de treino baseado nos dias disponíveis

        Args:
            dias_semana: Número de dias de treino por semana

        Returns:
            str: Tipo de divisão (ABC, ABCD, etc.)
        """
        if dias_semana <= 3:
            return "ABC"  # Divisão em 3 treinos (Push/Pull/Legs ou similar)
        elif dias_semana == 4:
            return "ABCD"  # Divisão em 4 treinos
        elif dias_semana == 5:
            return "ABCDE"  # Divisão em 5 treinos
        else:
            return "ABCDEF"  # Divisão em 6 treinos

    def _generate_program(self, user_profile: UserProfile, split_type: str) -> Dict:
        """
        Gera o programa de treino completo

        Args:
            user_profile: Perfil do usuário
            split_type: Tipo de divisão

        Returns:
            Dict: Programa de treino estruturado
        """
        is_gym = "academia" in user_profile.local_treino.lower()
        location = "academia" if is_gym else "home"

        # Define sets e reps baseado no nível
        sets_reps = self._get_sets_reps(user_profile.nivel_experiencia)

        if split_type == "ABC":
            return self._generate_abc_split(location, sets_reps, user_profile.nivel_experiencia)
        elif split_type == "ABCD":
            return self._generate_abcd_split(location, sets_reps, user_profile.nivel_experiencia)
        elif split_type == "ABCDE":
            return self._generate_abcde_split(location, sets_reps, user_profile.nivel_experiencia)
        else:
            return self._generate_abcdef_split(location, sets_reps, user_profile.nivel_experiencia)

    def _get_sets_reps(self, nivel: str) -> Dict:
        """
        Define séries e repetições baseado no nível

        Args:
            nivel: Nível de experiência

        Returns:
            Dict: Configuração de séries e repetições
        """
        if nivel == "Iniciante":
            return {
                "series": 3,
                "reps": "10-12",
                "descanso": "60-90s",
                "volume": "baixo-moderado"
            }
        elif nivel == "Intermediário":
            return {
                "series": 4,
                "reps": "8-12",
                "descanso": "90-120s",
                "volume": "moderado-alto"
            }
        else:  # Avançado
            return {
                "series": 4,
                "reps": "6-12",
                "descanso": "120-180s",
                "volume": "alto"
            }

    def _generate_abc_split(self, location: str, sets_reps: Dict, nivel: str) -> Dict:
        """Gera divisão ABC (Push/Pull/Legs)"""
        exercises = self.exercise_database

        return {
            "A - PUSH (Peito, Ombros, Tríceps)": [
                {"exercicio": exercises["peito"][location][0], "series": sets_reps["series"], "reps": sets_reps["reps"]},
                {"exercicio": exercises["peito"][location][1], "series": sets_reps["series"], "reps": sets_reps["reps"]},
                {"exercicio": exercises["ombros"][location][0], "series": sets_reps["series"], "reps": sets_reps["reps"]},
                {"exercicio": exercises["ombros"][location][1], "series": sets_reps["series"], "reps": sets_reps["reps"]},
                {"exercicio": exercises["triceps"][location][0], "series": sets_reps["series"], "reps": sets_reps["reps"]},
                {"exercicio": exercises["triceps"][location][1], "series": sets_reps["series"], "reps": sets_reps["reps"]},
            ],
            "B - PULL (Costas, Bíceps)": [
                {"exercicio": exercises["costas"][location][0], "series": sets_reps["series"], "reps": sets_reps["reps"]},
                {"exercicio": exercises["costas"][location][1], "series": sets_reps["series"], "reps": sets_reps["reps"]},
                {"exercicio": exercises["costas"][location][2], "series": sets_reps["series"], "reps": sets_reps["reps"]},
                {"exercicio": exercises["biceps"][location][0], "series": sets_reps["series"], "reps": sets_reps["reps"]},
                {"exercicio": exercises["biceps"][location][1], "series": sets_reps["series"], "reps": sets_reps["reps"]},
                {"exercicio": exercises["biceps"][location][2], "series": sets_reps["series"], "reps": sets_reps["reps"]},
            ],
            "C - LEGS (Pernas completo)": [
                {"exercicio": exercises["pernas"][location][0], "series": sets_reps["series"], "reps": sets_reps["reps"]},
                {"exercicio": exercises["pernas"][location][1], "series": sets_reps["series"], "reps": sets_reps["reps"]},
                {"exercicio": exercises["pernas"][location][2], "series": sets_reps["series"], "reps": sets_reps["reps"]},
                {"exercicio": exercises["pernas"][location][3], "series": sets_reps["series"], "reps": sets_reps["reps"]},
                {"exercicio": exercises["pernas"][location][4], "series": sets_reps["series"], "reps": sets_reps["reps"]},
                {"exercicio": exercises["pernas"][location][5], "series": sets_reps["series"], "reps": sets_reps["reps"]},
            ]
        }

    def _generate_abcd_split(self, location: str, sets_reps: Dict, nivel: str) -> Dict:
        """Gera divisão ABCD"""
        exercises = self.exercise_database

        return {
            "A - Peito e Tríceps": [
                {"exercicio": exercises["peito"][location][0], "series": sets_reps["series"], "reps": sets_reps["reps"]},
                {"exercicio": exercises["peito"][location][1], "series": sets_reps["series"], "reps": sets_reps["reps"]},
                {"exercicio": exercises["peito"][location][2], "series": sets_reps["series"], "reps": sets_reps["reps"]},
                {"exercicio": exercises["triceps"][location][0], "series": sets_reps["series"], "reps": sets_reps["reps"]},
                {"exercicio": exercises["triceps"][location][1], "series": sets_reps["series"], "reps": sets_reps["reps"]},
            ],
            "B - Costas e Bíceps": [
                {"exercicio": exercises["costas"][location][0], "series": sets_reps["series"], "reps": sets_reps["reps"]},
                {"exercicio": exercises["costas"][location][1], "series": sets_reps["series"], "reps": sets_reps["reps"]},
                {"exercicio": exercises["costas"][location][2], "series": sets_reps["series"], "reps": sets_reps["reps"]},
                {"exercicio": exercises["biceps"][location][0], "series": sets_reps["series"], "reps": sets_reps["reps"]},
                {"exercicio": exercises["biceps"][location][1], "series": sets_reps["series"], "reps": sets_reps["reps"]},
            ],
            "C - Pernas (Quadríceps e Panturrilha)": [
                {"exercicio": exercises["pernas"][location][0], "series": sets_reps["series"], "reps": sets_reps["reps"]},
                {"exercicio": exercises["pernas"][location][1], "series": sets_reps["series"], "reps": sets_reps["reps"]},
                {"exercicio": exercises["pernas"][location][2], "series": sets_reps["series"], "reps": sets_reps["reps"]},
                {"exercicio": exercises["pernas"][location][6], "series": sets_reps["series"], "reps": sets_reps["reps"]},
            ],
            "D - Ombros e Posterior (Glúteos/Isquios)": [
                {"exercicio": exercises["ombros"][location][0], "series": sets_reps["series"], "reps": sets_reps["reps"]},
                {"exercicio": exercises["ombros"][location][1], "series": sets_reps["series"], "reps": sets_reps["reps"]},
                {"exercicio": exercises["ombros"][location][2], "series": sets_reps["series"], "reps": sets_reps["reps"]},
                {"exercicio": exercises["pernas"][location][3], "series": sets_reps["series"], "reps": sets_reps["reps"]},
                {"exercicio": exercises["pernas"][location][4], "series": sets_reps["series"], "reps": sets_reps["reps"]},
            ]
        }

    def _generate_abcde_split(self, location: str, sets_reps: Dict, nivel: str) -> Dict:
        """Gera divisão ABCDE"""
        exercises = self.exercise_database

        return {
            "A - Peito": [
                {"exercicio": exercises["peito"][location][0], "series": sets_reps["series"], "reps": sets_reps["reps"]},
                {"exercicio": exercises["peito"][location][1], "series": sets_reps["series"], "reps": sets_reps["reps"]},
                {"exercicio": exercises["peito"][location][2], "series": sets_reps["series"], "reps": sets_reps["reps"]},
                {"exercicio": exercises["peito"][location][3], "series": sets_reps["series"], "reps": sets_reps["reps"]},
            ],
            "B - Costas": [
                {"exercicio": exercises["costas"][location][0], "series": sets_reps["series"], "reps": sets_reps["reps"]},
                {"exercicio": exercises["costas"][location][1], "series": sets_reps["series"], "reps": sets_reps["reps"]},
                {"exercicio": exercises["costas"][location][2], "series": sets_reps["series"], "reps": sets_reps["reps"]},
                {"exercicio": exercises["costas"][location][3], "series": sets_reps["series"], "reps": sets_reps["reps"]},
            ],
            "C - Pernas (Quadríceps)": [
                {"exercicio": exercises["pernas"][location][0], "series": sets_reps["series"], "reps": sets_reps["reps"]},
                {"exercicio": exercises["pernas"][location][1], "series": sets_reps["series"], "reps": sets_reps["reps"]},
                {"exercicio": exercises["pernas"][location][2], "series": sets_reps["series"], "reps": sets_reps["reps"]},
                {"exercicio": exercises["pernas"][location][6], "series": sets_reps["series"], "reps": sets_reps["reps"]},
            ],
            "D - Ombros e Braços": [
                {"exercicio": exercises["ombros"][location][0], "series": sets_reps["series"], "reps": sets_reps["reps"]},
                {"exercicio": exercises["ombros"][location][1], "series": sets_reps["series"], "reps": sets_reps["reps"]},
                {"exercicio": exercises["biceps"][location][0], "series": sets_reps["series"], "reps": sets_reps["reps"]},
                {"exercicio": exercises["triceps"][location][0], "series": sets_reps["series"], "reps": sets_reps["reps"]},
            ],
            "E - Posterior (Glúteos/Isquios)": [
                {"exercicio": exercises["pernas"][location][3], "series": sets_reps["series"], "reps": sets_reps["reps"]},
                {"exercicio": exercises["pernas"][location][4], "series": sets_reps["series"], "reps": sets_reps["reps"]},
                {"exercicio": exercises["pernas"][location][5], "series": sets_reps["series"], "reps": sets_reps["reps"]},
            ]
        }

    def _generate_abcdef_split(self, location: str, sets_reps: Dict, nivel: str) -> Dict:
        """Gera divisão ABCDEF (6 dias - divisão alta frequência)"""
        # Similar ao ABCDE, mas com repetição de grupos ou maior especialização
        base_split = self._generate_abcde_split(location, sets_reps, nivel)
        base_split["F - Treino Auxiliar (Braços/Core)"] = [
            {"exercicio": self.exercise_database["biceps"][location][0], "series": sets_reps["series"], "reps": sets_reps["reps"]},
            {"exercicio": self.exercise_database["biceps"][location][1], "series": sets_reps["series"], "reps": sets_reps["reps"]},
            {"exercicio": self.exercise_database["triceps"][location][0], "series": sets_reps["series"], "reps": sets_reps["reps"]},
            {"exercicio": self.exercise_database["triceps"][location][1], "series": sets_reps["series"], "reps": sets_reps["reps"]},
        ]
        return base_split

    def _format_training_plan(self, user_profile: UserProfile, split_type: str, program: Dict) -> str:
        """
        Formata o plano de treino para exibição

        Args:
            user_profile: Perfil do usuário
            split_type: Tipo de divisão
            program: Programa gerado

        Returns:
            str: Plano formatado
        """
        sets_reps = self._get_sets_reps(user_profile.nivel_experiencia)

        output = f"""
╔══════════════════════════════════════════════════════════════════════╗
║              PLANO DE TREINO PERSONALIZADO - HCP                     ║
╚══════════════════════════════════════════════════════════════════════╝

👤 ATLETA: {user_profile.nome}
📅 FREQUÊNCIA: {user_profile.dias_treino_semana}x por semana
⏱️  DURAÇÃO: ~{user_profile.minutos_por_sessao} minutos por sessão
🎯 OBJETIVO: {user_profile.objetivo}
💪 NÍVEL: {user_profile.nivel_experiencia}
🏋️ DIVISÃO: {split_type} ({len(program)} treinos)

═══════════════════════════════════════════════════════════════════════

📊 PARÂMETROS DE TREINO:
   • Séries por Exercício: {sets_reps["series"]}
   • Repetições: {sets_reps["reps"]}
   • Descanso entre Séries: {sets_reps["descanso"]}
   • Volume de Treino: {sets_reps["volume"]}

═══════════════════════════════════════════════════════════════════════

"""

        # Adiciona cada treino
        for treino_nome, exercicios in program.items():
            output += f"\n🔹 {treino_nome}\n"
            output += "─" * 70 + "\n"

            for i, ex in enumerate(exercicios, 1):
                output += f"   {i}. {ex['exercicio']}\n"
                output += f"      → {ex['series']} séries x {ex['reps']} repetições\n"
                output += f"      → Descanso: {sets_reps['descanso']}\n\n"

        # Adiciona princípios de progressão
        output += self._get_progression_guidelines(user_profile.nivel_experiencia)

        # Adiciona dicas de execução
        output += self._get_execution_tips()

        return output

    def _get_progression_guidelines(self, nivel: str) -> str:
        """
        Retorna diretrizes de progressão baseadas no nível

        Args:
            nivel: Nível de experiência

        Returns:
            str: Diretrizes formatadas
        """
        return f"""
═══════════════════════════════════════════════════════════════════════

⚡ PRINCÍPIO DA SOBRECARGA PROGRESSIVA

O músculo cresce quando é constantemente desafiado. Aplique progressão:

📈 SEMANAS 1-2: Aprenda a técnica perfeita, use carga moderada
📈 SEMANAS 3-4: Aumente a carga em 2.5-5kg quando conseguir fazer todas
              as séries e reps com boa forma
📈 SEMANAS 5-6: Continue aumentando carga OU adicione 1 série extra
              nos exercícios principais

🔄 DELOAD (Semana 7): Reduza volume/intensidade em 40% para recuperação

SINAIS PARA AUMENTAR CARGA:
✓ Consegue completar todas as séries/reps com boa técnica
✓ As últimas 2-3 reps ainda são desafiadoras (RIR 2-3)
✓ Recuperação está adequada entre treinos

⚠️  NÃO aumente carga se:
✗ A técnica está comprometida
✗ Sente dores articulares
✗ Não consegue completar as séries

═══════════════════════════════════════════════════════════════════════
"""

    def _get_execution_tips(self) -> str:
        """
        Retorna dicas de execução

        Returns:
            str: Dicas formatadas
        """
        return """
💡 DICAS DE EXECUÇÃO PARA HIPERTROFIA:

1️⃣  TEMPO SOB TENSÃO: Controle a descida (2-3 segundos), suba explosivo
2️⃣  AMPLITUDE COMPLETA: Use a máxima amplitude sem compensações
3️⃣  CONEXÃO MENTE-MÚSCULO: Foque no músculo trabalhando, não só no peso
4️⃣  RIR (Reps in Reserve): Deixe 2-3 repetições na reserva (não vá à falha)
5️⃣  AQUECIMENTO: 5-10 min de cardio leve + séries de aquecimento específico
6️⃣  BREATHING: Expire na fase concêntrica (subida), inspire na descida

📝 REGISTRO DE TREINO:
   Anote sempre: exercício, carga, séries, reps realizadas
   Isso permite acompanhar sua progressão real!

⚠️  AVISO DE SEGURANÇA:
   • Consulte um médico antes de iniciar
   • Se sentir dor aguda, pare imediatamente
   • Mantenha boa postura em todos os exercícios
   • Peça orientação de um profissional de Educação Física

═══════════════════════════════════════════════════════════════════════
"""
