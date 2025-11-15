# Configurações do sistema
PESO_MIN = 95.0
PESO_MAX = 105.0
CORES_VALIDAS = ["azul", "verde"]
COMPRIMENTO_MIN = 10.0
COMPRIMENTO_MAX = 20.0
CAPACIDADE_CAIXA = 10

# Armazenamento de dados
todas_pecas = []
caixas = [[]]  # Lista de listas, cada sublista é uma caixa
pecas_reprovadas = []
total_aprovadas = 0
total_reprovadas = 0


def print_colorido(texto, cor, negrito=False):
    """Imprime texto colorido no terminal"""
    cores = {
        "vermelho": "\033[91m",
        "verde": "\033[92m",
        "amarelo": "\033[93m",
        "azul": "\033[94m",
        "ciano": "\033[96m",
        "branco": "\033[97m",
        "reset": "\033[0m"
    }
    negrito_code = "\033[1m" if negrito else ""
    cor_code = cores.get(cor.lower(), cores["branco"])
    print(f"{negrito_code}{cor_code}{texto}{cores['reset']}")


def limpar_tela():
    """Limpa a tela do terminal"""
    import os
    os.system('cls' if os.name == 'nt' else 'clear')


def pausar():
    """Pausa e aguarda o usuário pressionar Enter"""
    input("\nPressione Enter para continuar...")


def avaliar_peca(peca):
    """Avalia se uma peça está aprovada ou reprovada
    Retorna: (aprovada: bool, motivos: list)"""
    motivos = []

    # Verificar peso
    if peca["peso"] < PESO_MIN or peca["peso"] > PESO_MAX:
        motivos.append(f"Peso fora do padrão: {peca['peso']}g (esperado: {PESO_MIN}-{PESO_MAX}g)")

    # Verificar cor
    if peca["cor"].lower() not in CORES_VALIDAS:
        motivos.append(f"Cor inválida: {peca['cor']} (esperado: azul ou verde)")

    # Verificar comprimento
    if peca["comprimento"] < COMPRIMENTO_MIN or peca["comprimento"] > COMPRIMENTO_MAX:
        motivos.append(f"Comprimento fora do padrão: {peca['comprimento']}cm (esperado: {COMPRIMENTO_MIN}-{COMPRIMENTO_MAX}cm)")

    aprovada = len(motivos) == 0
    return aprovada, motivos


def armazenar_peca_aprovada(peca):
    """Armazena peça aprovada em uma caixa"""
    global caixas

    caixa_atual = caixas[-1]

    # Se a caixa atual está cheia, criar nova caixa
    if len(caixa_atual) >= CAPACIDADE_CAIXA:
        print_colorido(f"\n📦 Caixa {len(caixas)} FECHADA (10 peças)", "ciano")
        caixas.append([])
        print_colorido(f"📦 Nova Caixa {len(caixas)} ABERTA\n", "ciano")
        caixa_atual = caixas[-1]

    caixa_atual.append(peca)


def processar_peca(peca):
    """Processa uma peça: avalia e armazena se aprovada"""
    global total_aprovadas, total_reprovadas, pecas_reprovadas

    aprovada, motivos = avaliar_peca(peca)

    if aprovada:
        armazenar_peca_aprovada(peca)
        total_aprovadas += 1
        print_colorido(f"✓ Peça {peca['id']} APROVADA", "verde")
    else:
        pecas_reprovadas.append((peca, motivos))
        total_reprovadas += 1
        print_colorido(f"✗ Peça {peca['id']} REPROVADA", "vermelho")
        for motivo in motivos:
            print_colorido(f"  - {motivo}", "amarelo")


def exibir_menu():
    """Exibe o menu principal"""
    print_colorido("\n" + "="*60, "ciano")
    print_colorido("🏭  SISTEMA DE CONTROLE DE QUALIDADE DE PEÇAS", "ciano", negrito=True)
    print_colorido("="*60, "ciano")
    print("\n1. 📝 Cadastrar nova peça")
    print("2. 📋 Listar peças aprovadas/reprovadas")
    print("3. 🗑️  Remover peça cadastrada")
    print("4. 📦 Listar caixas fechadas")
    print("5. 📊 Gerar relatório final")
    print("6. 🚪 Sair do Sistema")
    print_colorido("\n" + "="*60, "ciano")


def cadastrar_peca():
    """Cadastra uma nova peça no sistema"""
    limpar_tela()
    print_colorido("\n📝 CADASTRAR NOVA PEÇA", "verde", negrito=True)
    print_colorido("-" * 60, "verde")

    try:
        print("\nDigite os dados da peça:")
        peca_id = input("  ID da peça: ").strip()

        if not peca_id:
            print_colorido("\n✗ Erro: ID não pode estar vazio!", "vermelho")
            pausar()
            return

        # Verificar se já existe
        if any(p["id"] == peca_id for p in todas_pecas):
            print_colorido(f"\n✗ Erro: Peça com ID '{peca_id}' já existe!", "vermelho")
            pausar()
            return

        peso = float(input("  Peso (em gramas): "))
        cor = input("  Cor (azul/verde): ").strip().lower()
        comprimento = float(input("  Comprimento (em cm): "))

        peca = {
            "id": peca_id,
            "peso": peso,
            "cor": cor,
            "comprimento": comprimento
        }

        todas_pecas.append(peca)
        print()
        processar_peca(peca)

        print_colorido(f"\n✓ Peça {peca_id} cadastrada com sucesso!", "verde", negrito=True)

    except ValueError:
        print_colorido("\n✗ Erro: Valor inválido! Use números para peso e comprimento.", "vermelho")
    except Exception as e:
        print_colorido(f"\n✗ Erro ao cadastrar peça: {e}", "vermelho")

    pausar()


def listar_pecas():
    """Lista todas as peças cadastradas separadas por aprovadas e reprovadas"""
    limpar_tela()
    print_colorido("\n📋 PEÇAS APROVADAS E REPROVADAS", "azul", negrito=True)
    print_colorido("-" * 60, "azul")

    if not todas_pecas:
        print_colorido("\n⚠ Nenhuma peça cadastrada ainda.", "amarelo")
        pausar()
        return

    # Separar peças aprovadas e reprovadas
    pecas_aprovadas = []
    pecas_reprov = []

    for peca in todas_pecas:
        aprovada, motivos = avaliar_peca(peca)
        if aprovada:
            pecas_aprovadas.append(peca)
        else:
            pecas_reprov.append((peca, motivos))

    # Listar peças aprovadas
    print_colorido(f"\n✓ PEÇAS APROVADAS ({len(pecas_aprovadas)})", "verde", negrito=True)
    print_colorido("-" * 60, "verde")

    if pecas_aprovadas:
        for i, peca in enumerate(pecas_aprovadas, 1):
            print(f"\n{i}. ID: {peca['id']}")
            print(f"   Peso: {peca['peso']}g | Cor: {peca['cor']} | Comprimento: {peca['comprimento']}cm")
    else:
        print("Nenhuma peça aprovada.")

    # Listar peças reprovadas
    print_colorido(f"\n\n✗ PEÇAS REPROVADAS ({len(pecas_reprov)})", "vermelho", negrito=True)
    print_colorido("-" * 60, "vermelho")

    if pecas_reprov:
        for i, (peca, motivos) in enumerate(pecas_reprov, 1):
            print(f"\n{i}. ID: {peca['id']}")
            print(f"   Peso: {peca['peso']}g | Cor: {peca['cor']} | Comprimento: {peca['comprimento']}cm")
            print_colorido("   Motivos da reprovação:", "amarelo")
            for motivo in motivos:
                print_colorido(f"     • {motivo}", "amarelo")
    else:
        print("Nenhuma peça reprovada.")

    pausar()


def remover_peca():
    """Remove uma peça do sistema"""
    limpar_tela()
    print_colorido("\n🗑️  REMOVER PEÇA CADASTRADA", "vermelho", negrito=True)
    print_colorido("-" * 60, "vermelho")

    if not todas_pecas:
        print_colorido("\n⚠ Nenhuma peça cadastrada para remover.", "amarelo")
        pausar()
        return

    print("\nPeças cadastradas:")
    for i, peca in enumerate(todas_pecas, 1):
        aprovada, _ = avaliar_peca(peca)
        status = "✓" if aprovada else "✗"
        cor_status = "verde" if aprovada else "vermelho"
        print(f"{i}. ", end="")
        print_colorido(status, cor_status, negrito=False)
        print(f" ID: {peca['id']} | Peso: {peca['peso']}g | Cor: {peca['cor']} | Comprimento: {peca['comprimento']}cm")

    try:
        opcao = input("\nDigite o número da peça para remover (ou 0 para cancelar): ").strip()

        if opcao == "0":
            print_colorido("\nOperação cancelada.", "amarelo")
            pausar()
            return

        indice = int(opcao) - 1

        if 0 <= indice < len(todas_pecas):
            peca_removida = todas_pecas.pop(indice)

            # Reprocessar todas as peças
            print_colorido(f"\n⚠ Reprocessando sistema...", "amarelo")
            reprocessar_sistema()

            print_colorido(f"\n✓ Peça {peca_removida['id']} removida com sucesso!", "verde", negrito=True)
        else:
            print_colorido("\n✗ Número inválido!", "vermelho")

    except ValueError:
        print_colorido("\n✗ Entrada inválida! Digite um número.", "vermelho")
    except Exception as e:
        print_colorido(f"\n✗ Erro ao remover peça: {e}", "vermelho")

    pausar()


def reprocessar_sistema():
    """Reprocessa todas as peças do sistema"""
    global caixas, pecas_reprovadas, total_aprovadas, total_reprovadas

    # Resetar variáveis
    caixas = [[]]
    pecas_reprovadas = []
    total_aprovadas = 0
    total_reprovadas = 0

    # Reprocessar todas as peças
    for peca in todas_pecas:
        processar_peca(peca)


def listar_caixas_fechadas():
    """Lista apenas as caixas que estão fechadas (completas com 10 peças)"""
    limpar_tela()
    print_colorido("\n📦 CAIXAS FECHADAS", "ciano", negrito=True)
    print_colorido("-" * 60, "ciano")

    caixas_fechadas = [caixa for caixa in caixas if len(caixa) >= CAPACIDADE_CAIXA]

    if not caixas_fechadas:
        print_colorido("\n⚠ Nenhuma caixa fechada ainda.", "amarelo")
        print("\nAs caixas são fechadas automaticamente quando atingem 10 peças aprovadas.")
        pausar()
        return

    print(f"\nTotal de caixas fechadas: {len(caixas_fechadas)}\n")

    for i, caixa in enumerate(caixas_fechadas, 1):
        print_colorido(f"📦 Caixa {i} - FECHADA", "verde", negrito=True)
        print(f"   Capacidade: {len(caixa)}/10 peças")
        print(f"   Peças contidas:")

        for j, peca in enumerate(caixa, 1):
            print(f"     {j}. ID: {peca['id']} | Peso: {peca['peso']}g | Cor: {peca['cor']} | Comprimento: {peca['comprimento']}cm")
        print()

    pausar()


def gerar_relatorio():
    """Gera relatório consolidado do sistema"""
    limpar_tela()
    print_colorido("\n" + "="*60, "ciano")
    print_colorido("RELATÓRIO DE CONTROLE DE QUALIDADE", "ciano", negrito=True)
    print_colorido("="*60, "ciano")

    # Total de peças
    print()
    print_colorido(f"Total de peças processadas: {total_aprovadas + total_reprovadas}", "branco", negrito=True)
    print_colorido(f"✓ Peças aprovadas: {total_aprovadas}", "verde", negrito=True)
    print_colorido(f"✗ Peças reprovadas: {total_reprovadas}", "vermelho", negrito=True)

    # Detalhes das peças reprovadas
    if pecas_reprovadas:
        print()
        print_colorido("DETALHES DAS PEÇAS REPROVADAS:", "amarelo", negrito=True)
        print_colorido("-" * 60, "amarelo")
        for peca, motivos in pecas_reprovadas:
            print(f"\nPeça ID: {peca['id']}")
            print(f"  Peso: {peca['peso']}g | Cor: {peca['cor']} | Comprimento: {peca['comprimento']}cm")
            print_colorido("  Motivos da reprovação:", "vermelho")
            for motivo in motivos:
                print_colorido(f"    • {motivo}", "amarelo")

    # Informações das caixas
    print()
    print_colorido("CAIXAS UTILIZADAS:", "ciano", negrito=True)
    print_colorido("-" * 60, "ciano")

    caixas_cheias = len([c for c in caixas if len(c) >= CAPACIDADE_CAIXA])
    caixas_parciais = len([c for c in caixas if len(c) < CAPACIDADE_CAIXA])

    print(f"Total de caixas: {len(caixas)}")
    print(f"Caixas fechadas (completas): {caixas_cheias}")
    print(f"Caixas em uso (parciais): {caixas_parciais}")

    print()
    for i, caixa in enumerate(caixas, 1):
        status = "FECHADA" if len(caixa) >= CAPACIDADE_CAIXA else "EM USO"
        cor = "verde" if len(caixa) >= CAPACIDADE_CAIXA else "amarelo"
        print_colorido(f"  Caixa {i}: {len(caixa)}/10 peças - {status}", cor)

    print_colorido("\n" + "="*60 + "\n", "ciano")
    pausar()


def executar_menu():
    """Executa o menu interativo"""
    while True:
        limpar_tela()
        exibir_menu()

        opcao = input("\nEscolha uma opção: ").strip()

        if opcao == "1":
            cadastrar_peca()
        elif opcao == "2":
            listar_pecas()
        elif opcao == "3":
            remover_peca()
        elif opcao == "4":
            listar_caixas_fechadas()
        elif opcao == "5":
            gerar_relatorio()
        elif opcao == "6":
            limpar_tela()
            print_colorido("\n👋 Obrigado por usar o Sistema de Controle de Qualidade!", "ciano", negrito=True)
            print_colorido("🏭 Encerrando sistema...\n", "ciano")
            break
        else:
            print_colorido("\n✗ Opção inválida! Escolha uma opção de 1 a 6.", "vermelho")
            pausar()


# Executar o programa
if __name__ == "__main__":
    executar_menu()
