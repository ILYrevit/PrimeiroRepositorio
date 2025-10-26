"""
Módulo de Perfil do Usuário

Gerencia todas as informações pessoais, objetivos e características
do usuário para personalização completa do coaching.
"""

from typing import Optional, Dict
from datetime import datetime
import math


class UserProfile:
    """
    Classe que representa o perfil completo do usuário

    Armazena todas as informações necessárias para personalização
    dos planos de treino e nutrição.
    """

    def __init__(
        self,
        nome: str,
        idade: int,
        altura: float,
        peso: float,
        percentual_gordura: Optional[float],
        objetivo: str,
        biotipo: str,
        nivel_experiencia: str,
        dias_treino_semana: int,
        minutos_por_sessao: int,
        local_treino: str,
        restricoes_dieteticas: str,
        nivel_atividade_diaria: str
    ):
        """
        Inicializa o perfil do usuário

        Args:
            nome: Nome do usuário
            idade: Idade em anos
            altura: Altura em centímetros
            peso: Peso em quilogramas
            percentual_gordura: Percentual de gordura corporal (opcional)
            objetivo: Objetivo principal (ganho de massa, recomposição, etc.)
            biotipo: Tipo corporal (ectomorfo, mesomorfo, endomorfo)
            nivel_experiencia: Nível de experiência no treino
            dias_treino_semana: Número de dias de treino por semana
            minutos_por_sessao: Duração da sessão de treino em minutos
            local_treino: Local onde treina
            restricoes_dieteticas: Restrições ou preferências alimentares
            nivel_atividade_diaria: Nível de atividade física diária
        """
        self.nome = nome
        self.idade = idade
        self.altura = altura
        self.peso = peso
        self.percentual_gordura = percentual_gordura or self.estimate_body_fat()
        self.objetivo = objetivo
        self.biotipo = biotipo
        self.nivel_experiencia = nivel_experiencia
        self.dias_treino_semana = dias_treino_semana
        self.minutos_por_sessao = minutos_por_sessao
        self.local_treino = local_treino
        self.restricoes_dieteticas = restricoes_dieteticas
        self.nivel_atividade_diaria = nivel_atividade_diaria
        self.data_criacao = datetime.now().isoformat()

        # Cálculos derivados
        self.imc = self.calculate_bmi()
        self.massa_magra = self.calculate_lean_mass()
        self.massa_gorda = self.calculate_fat_mass()

    def calculate_bmi(self) -> float:
        """
        Calcula o Índice de Massa Corporal (IMC)

        Returns:
            float: IMC calculado
        """
        altura_metros = self.altura / 100
        return round(self.peso / (altura_metros ** 2), 2)

    def estimate_body_fat(self) -> float:
        """
        Estima o percentual de gordura corporal usando fórmula do IMC

        Returns:
            float: Estimativa do percentual de gordura
        """
        # Fórmula aproximada baseada em IMC e idade
        # (adultos, pode variar significativamente)
        bmi = self.calculate_bmi()

        # Fórmula de Deurenberg et al. (1991)
        bf = (1.20 * bmi) + (0.23 * self.idade) - 10.8

        return round(max(5, min(50, bf)), 1)  # Limita entre 5% e 50%

    def calculate_lean_mass(self) -> float:
        """
        Calcula a massa magra (livre de gordura)

        Returns:
            float: Massa magra em kg
        """
        fat_mass = self.calculate_fat_mass()
        return round(self.peso - fat_mass, 2)

    def calculate_fat_mass(self) -> float:
        """
        Calcula a massa gorda

        Returns:
            float: Massa gorda em kg
        """
        return round(self.peso * (self.percentual_gordura / 100), 2)

    def get_classification(self) -> Dict[str, str]:
        """
        Retorna classificações baseadas nos dados do usuário

        Returns:
            Dict[str, str]: Dicionário com classificações
        """
        # Classificação do IMC
        if self.imc < 18.5:
            imc_class = "Abaixo do peso"
        elif 18.5 <= self.imc < 25:
            imc_class = "Peso normal"
        elif 25 <= self.imc < 30:
            imc_class = "Sobrepeso"
        else:
            imc_class = "Obesidade"

        # Classificação de gordura corporal (homem adulto típico)
        if self.percentual_gordura < 6:
            bf_class = "Essencial"
        elif 6 <= self.percentual_gordura < 14:
            bf_class = "Atlético"
        elif 14 <= self.percentual_gordura < 18:
            bf_class = "Fitness"
        elif 18 <= self.percentual_gordura < 25:
            bf_class = "Aceitável"
        else:
            bf_class = "Alto"

        return {
            "imc": imc_class,
            "gordura_corporal": bf_class
        }

    def to_dict(self) -> Dict:
        """
        Converte o perfil para dicionário

        Returns:
            Dict: Perfil em formato de dicionário
        """
        return {
            "nome": self.nome,
            "idade": self.idade,
            "altura": self.altura,
            "peso": self.peso,
            "percentual_gordura": self.percentual_gordura,
            "objetivo": self.objetivo,
            "biotipo": self.biotipo,
            "nivel_experiencia": self.nivel_experiencia,
            "dias_treino_semana": self.dias_treino_semana,
            "minutos_por_sessao": self.minutos_por_sessao,
            "local_treino": self.local_treino,
            "restricoes_dieteticas": self.restricoes_dieteticas,
            "nivel_atividade_diaria": self.nivel_atividade_diaria,
            "data_criacao": self.data_criacao,
            "imc": self.imc,
            "massa_magra": self.massa_magra,
            "massa_gorda": self.massa_gorda
        }

    @classmethod
    def from_dict(cls, data: Dict) -> 'UserProfile':
        """
        Cria um UserProfile a partir de um dicionário

        Args:
            data: Dicionário com os dados do perfil

        Returns:
            UserProfile: Instância criada
        """
        return cls(
            nome=data["nome"],
            idade=data["idade"],
            altura=data["altura"],
            peso=data["peso"],
            percentual_gordura=data.get("percentual_gordura"),
            objetivo=data["objetivo"],
            biotipo=data["biotipo"],
            nivel_experiencia=data["nivel_experiencia"],
            dias_treino_semana=data["dias_treino_semana"],
            minutos_por_sessao=data["minutos_por_sessao"],
            local_treino=data["local_treino"],
            restricoes_dieteticas=data["restricoes_dieteticas"],
            nivel_atividade_diaria=data["nivel_atividade_diaria"]
        )

    def display(self) -> str:
        """
        Retorna uma representação formatada do perfil

        Returns:
            str: Perfil formatado para exibição
        """
        classifications = self.get_classification()

        return f"""
╔══════════════════════════════════════════════════════════════════════╗
║                    PERFIL DO USUÁRIO                                 ║
╚══════════════════════════════════════════════════════════════════════╝

👤 DADOS PESSOAIS:
   Nome: {self.nome}
   Idade: {self.idade} anos
   Altura: {self.altura} cm
   Peso: {self.peso} kg

📊 COMPOSIÇÃO CORPORAL:
   IMC: {self.imc} ({classifications['imc']})
   Gordura Corporal: {self.percentual_gordura}% ({classifications['gordura_corporal']})
   Massa Magra: {self.massa_magra} kg
   Massa Gorda: {self.massa_gorda} kg

🎯 OBJETIVO:
   {self.objetivo}

🧬 CARACTERÍSTICAS:
   Biotipo: {self.biotipo}
   Nível de Experiência: {self.nivel_experiencia}

💪 TREINO:
   Dias por Semana: {self.dias_treino_semana}
   Minutos por Sessão: {self.minutos_por_sessao}
   Local: {self.local_treino}

🥗 NUTRIÇÃO:
   Restrições: {self.restricoes_dieteticas or 'Nenhuma'}
   Atividade Diária: {self.nivel_atividade_diaria}

📅 Perfil criado em: {self.data_criacao.split('T')[0]}
"""

    def __str__(self) -> str:
        """Representação em string do perfil"""
        return f"UserProfile({self.nome}, {self.idade} anos, {self.objetivo})"

    def __repr__(self) -> str:
        """Representação técnica do perfil"""
        return f"UserProfile(nome='{self.nome}', objetivo='{self.objetivo}')"
