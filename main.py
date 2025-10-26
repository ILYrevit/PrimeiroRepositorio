#!/usr/bin/env python3
"""
HYPERTROPHY COACH PRO (HCP) - Main Application

Aplicação principal do Hypertrophy Coach Pro
Um assistente de IA especializado em hipertrofia muscular

Autor: Hypertrophy Coach Pro Team
Versão: 1.0.0
"""

import sys
import os

# Adiciona o diretório raiz ao path para imports
sys.path.insert(0, os.path.dirname(__file__))

from hypertrophy_coach_pro import HypertrophyCoachPro


def clear_screen():
    """Limpa a tela do terminal"""
    os.system('cls' if os.name == 'nt' else 'clear')


def pause():
    """Pausa para o usuário ler a mensagem"""
    input("\n\nPressione ENTER para continuar...")


def main():
    """Função principal da aplicação"""
    # Inicializa o HCP
    hcp = HypertrophyCoachPro()

    # Tenta carregar perfil existente
    existing_profile = hcp.load_user_profile()

    # Mostra mensagem de boas-vindas
    clear_screen()
    print(hcp.welcome_message())

    if existing_profile:
        print(f"\n✅ Perfil encontrado: {existing_profile.nome}")
        choice = input("\nDeseja usar este perfil? (s/n): ").strip().lower()
        if choice != 's':
            existing_profile = None

    pause()

    # Loop principal
    while True:
        clear_screen()
        print(hcp.show_menu())

        try:
            opcao = input("\n➤ Sua escolha: ").strip()

            if opcao == "1":
                # Coletar/Atualizar dados
                clear_screen()
                hcp.collect_user_data_interactive()
                pause()

            elif opcao == "2":
                # Gerar plano de treino
                clear_screen()
                if not hcp.user_profile:
                    print("⚠️ Você precisa coletar os dados primeiro! (Opção 1)")
                else:
                    print(hcp.generate_training_plan())
                pause()

            elif opcao == "3":
                # Gerar plano nutricional
                clear_screen()
                if not hcp.user_profile:
                    print("⚠️ Você precisa coletar os dados primeiro! (Opção 1)")
                else:
                    print(hcp.generate_nutrition_plan())
                pause()

            elif opcao == "4":
                # Registrar progresso
                clear_screen()
                if not hcp.user_profile:
                    print("⚠️ Você precisa coletar os dados primeiro! (Opção 1)")
                else:
                    progress_data = hcp.progress_tracker.collect_progress_interactive()
                    print(hcp.track_progress(progress_data))
                pause()

            elif opcao == "5":
                # Solicitar ajuste no plano
                clear_screen()
                print("╔══════════════════════════════════════════════════════════════════════╗")
                print("║                  SOLICITAÇÃO DE AJUSTE NO PLANO                      ║")
                print("╚══════════════════════════════════════════════════════════════════════╝\n")
                print("Por favor, descreva sua situação atual:")
                print("1. O treino está muito fácil")
                print("2. O treino está muito difícil")
                print("3. Não estou vendo progresso")
                print("4. Estou com muita fome")
                print("5. Estou sem energia\n")

                ajuste_tipo = input("Escolha (1-5): ").strip()

                if ajuste_tipo == "1":
                    print("\n📈 TREINO MUITO FÁCIL:")
                    print("• Aumente a carga em 2.5-5kg")
                    print("• Adicione 1 série extra nos exercícios principais")
                    print("• Reduza descanso entre séries em 15-30s")
                    print("• Experimente técnicas avançadas (drop sets, rest-pause)")
                elif ajuste_tipo == "2":
                    print("\n📉 TREINO MUITO DIFÍCIL:")
                    print("• Reduza a carga em 10-15%")
                    print("• Remova 1 série de cada exercício")
                    print("• Aumente descanso entre séries")
                    print("• Foque em técnica perfeita")
                elif ajuste_tipo == "3":
                    print("\n🔄 SEM PROGRESSO:")
                    print("• Registre seu progresso (opção 4) para análise detalhada")
                    print("• Revise: Calorias, Proteína, Sono, Estresse")
                    print("• Pode ser platô normal - seja paciente!")
                elif ajuste_tipo == "4":
                    print("\n🍽️ MUITA FOME:")
                    print("• Adicione +200 kcal/dia (principalmente carboidratos)")
                    print("• Distribua em mais refeições")
                    print("• Aumente volume de vegetais (saciam sem calorias)")
                    print("• Verifique se está dormindo bem")
                elif ajuste_tipo == "5":
                    print("\n⚡ SEM ENERGIA:")
                    print("• Adicione +200-300 kcal (carboidratos pré-treino)")
                    print("• Priorize sono (7-9h)")
                    print("• Reduza volume de treino temporariamente")
                    print("• Tire 1 dia extra de descanso")

                pause()

            elif opcao == "6":
                # Motivação e dicas
                clear_screen()
                print("╔══════════════════════════════════════════════════════════════════════╗")
                print("║              MOTIVAÇÃO E DICAS COMPORTAMENTAIS                       ║")
                print("╚══════════════════════════════════════════════════════════════════════╝\n")
                print("Escolha o tema:")
                print("1. Mensagem motivacional")
                print("2. Estratégias de formação de hábitos")
                print("3. Dicas de sono e recuperação")
                print("4. Informações sobre suplementação")
                print("5. Mentalidade de crescimento\n")

                tema = input("Escolha (1-5): ").strip()

                if tema == "1":
                    print("\n" + "="*70)
                    contextos = hcp.motivation_coach.get_all_contexts()
                    print("Contextos disponíveis:")
                    for i, ctx in enumerate(contextos, 1):
                        print(f"{i}. {ctx}")
                    ctx_choice = int(input("\nEscolha o contexto: ").strip()) - 1
                    if 0 <= ctx_choice < len(contextos):
                        print("\n💪 " + hcp.get_motivation(contextos[ctx_choice]))
                elif tema == "2":
                    print(hcp.motivation_coach.get_habit_strategy("atomic_habits"))
                elif tema == "3":
                    print(hcp.motivation_coach.get_sleep_tips())
                elif tema == "4":
                    print(hcp.motivation_coach.get_supplement_info())
                elif tema == "5":
                    print(hcp.motivation_coach.get_habit_strategy("mindset"))

                pause()

            elif opcao == "7":
                # Ver perfil atual
                clear_screen()
                print(hcp.display_profile())
                pause()

            elif opcao == "8":
                # Ajuda
                clear_screen()
                print("""
╔══════════════════════════════════════════════════════════════════════╗
║                    AJUDA - HYPERTROPHY COACH PRO                     ║
╚══════════════════════════════════════════════════════════════════════╝

🎯 COMO USAR O HCP:

1. Comece coletando seus dados (Opção 1)
2. Gere seu plano de treino personalizado (Opção 2)
3. Gere seu plano nutricional (Opção 3)
4. Registre seu progresso semanalmente (Opção 4)
5. Ajuste conforme necessário (Opção 5)

═══════════════════════════════════════════════════════════════════════

💡 DICAS IMPORTANTES:

• Consistência > Intensidade
• Registre seu progresso semanalmente para ajustes precisos
• Durma 7-9h por noite (crucial para hipertrofia)
• Consuma proteína suficiente (1.8-2.2g/kg)
• Seja paciente - hipertrofia leva tempo!

═══════════════════════════════════════════════════════════════════════

⚠️ AVISOS:

• Este é um sistema educacional baseado em evidências
• SEMPRE consulte médico antes de iniciar programa de exercícios
• SEMPRE consulte nutricionista para orientação nutricional
• Se sentir dores, pare e procure profissional

═══════════════════════════════════════════════════════════════════════

📞 SUPORTE:

Para dúvidas ou sugestões, consulte a documentação ou entre em
contato com um profissional de Educação Física qualificado.

═══════════════════════════════════════════════════════════════════════
""")
                pause()

            elif opcao == "0":
                # Sair
                clear_screen()
                print("\n" + "="*70)
                print(hcp.get_motivation("pos_treino"))
                print("\n👋 Até a próxima! Continue forte e consistente!")
                print("="*70 + "\n")
                break

            else:
                print("\n⚠️ Opção inválida! Escolha um número de 0 a 8.")
                pause()

        except KeyboardInterrupt:
            print("\n\n👋 Encerrando HCP... Até logo!")
            break
        except Exception as e:
            print(f"\n⚠️ Erro: {str(e)}")
            print("Por favor, tente novamente.")
            pause()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Programa encerrado pelo usuário. Até logo!")
        sys.exit(0)
