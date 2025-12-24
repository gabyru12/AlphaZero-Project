# play.py

import sys
import importlib
import time
import os
import subprocess

from games.gomoku import Gomoku
from games.pente import Pente

# =========================================================================== #
#               Para jogar usando o play.py digite no terminal:               #
#                  python play.py player_human player_human                   #
# =========================================================================== #

RED = "\033[31m"
BLUE = "\033[34m"
RESET = "\033[0m"

# ====== DYNAMIC PLAYER LOADING ======
def load_player(module_name, rules, size):
    # aceita 'player_mcts' ou 'player_mcts.py'
    module_name = module_name.replace(".py", "").strip()
    if not module_name.startswith("players."):
        module_name = f"players.{module_name}"

    module = importlib.import_module(module_name)

    if hasattr(module, "Player"):
        return module.Player(rules, size)

    raise ValueError(f"Nenhuma classe Player encontrada em {module_name}")


# ====== GAME MENU ======
def choose_game():
    print("\n=== Escolha o Jogo ===")
    print("1. Gomoku")
    print("2. Pente")
    while True:
        choice = input("Jogo: ").strip()
        if choice == "1":
            return "gomoku"
        elif choice == "2":
            return "pente"
        else:
            print("Opção inválida. Escolha 1 ou 2.")


def main():
    if len(sys.argv) != 3:
        print("Uso: python play.py <player1> <player2>")
        print("Exemplo: python play.py player_human player_mcts")
        sys.exit(1)

    player1_name, player2_name = sys.argv[1:3]

    # Menu interativo
    game_name = choose_game()
    size = 15

    # Inicializa o jogo
    if game_name == "gomoku":
        game = Gomoku(size)
    else:
        game = Pente(size)

    # Carrega os jogadores
    player1 = load_player(player1_name, game_name, size)
    player2 = load_player(player2_name, game_name, size)
    players = {1: player1, 2: player2}

    # Detectar se algum dos players é humano (pelo nome do módulo)
    def is_human_player(name: str) -> bool:
        base = name.replace(".py", "").strip().lower()
        return "human" in base  # "player_human"

    p1_is_human = is_human_player(player1_name)
    p2_is_human = is_human_player(player2_name)

    # Perguntar SE e COMO usar a interface para humanos
    use_gui_for_humans = False
    if p1_is_human or p2_is_human:
        print("\nComo quer introduzir as jogadas dos jogadores humanos?")
        print("1. Terminal (modo clássico)")
        print("2. Interface gráfica (Pygame)")
        choice = input("Opção (1/2): ").strip()
        use_gui_for_humans = (choice == "2")

    # === LOG DE JOGADAS PARA A INTERFACE-ESPELHO ===
    log_path = "mirror_log.txt"
    log_file = open(log_path, "w", encoding="utf-8")
    log_file.write(f"GAME {game_name}\n")
    log_file.flush()

    # === LOG DE INPUT PARA MOVIMENTOS HUMANOS PELA INTERFACE (se for o caso) ===
    input_path = "input_log.txt"
    last_input_lines = 0
    if use_gui_for_humans and (p1_is_human or p2_is_human):
        # limpa o ficheiro no início
        with open(input_path, "w", encoding="utf-8"):
            pass

    print(f"\n🎮 Iniciando {game_name.capitalize()}")
    print(f"{RED}●{RESET} Jogador 1: {player1_name} ({'HUMANO' if p1_is_human else 'BOT'})")
    print(f"{BLUE}●{RESET} Jogador 2: {player2_name} ({'HUMANO' if p2_is_human else 'BOT'})\n")

    game.display()

    # === LANÇAR AUTOMATICAMENTE A INTERFACE PYGAME EM MODO ESPELHO (se fizer sentido) ===
    # Regra:
    # - Se NÃO houver humanos -> lança sempre interface como espectador (bots vs bots)
    # - Se houver humanos:
    #     - e use_gui_for_humans == True -> interface controla os humanos
    #     - e use_gui_for_humans == False -> modo só terminal (não abre interface)
    launch_gui = False
    p1_h_flag = False
    p2_h_flag = False

    if not p1_is_human and not p2_is_human:
        # só bots => GUI como espectador
        launch_gui = True
        p1_h_flag = False
        p2_h_flag = False
    else:
        # há pelo menos um humano
        if use_gui_for_humans:
            launch_gui = True
            p1_h_flag = p1_is_human
            p2_h_flag = p2_is_human
        else:
            launch_gui = False  # modo terminal puro

    if launch_gui:
        try:
            script_path = os.path.join(os.path.dirname(__file__), "interface_pygame.py")
            subprocess.Popen([
                sys.executable,
                script_path,
                "mirror",
                game_name,
                "human" if p1_h_flag else "bot",
                "human" if p2_h_flag else "bot",
            ])
        except Exception as e:
            print(f"(Aviso) Não foi possível iniciar a interface gráfica: {e}")

    turn_number = 0

    # Loop principal
    while not game.is_game_over():
        current_player = game.current_player
        player = players[current_player]

        is_human_turn = (current_player == 1 and p1_is_human) or (current_player == 2 and p2_is_human)

        valid_move = False
        while not valid_move:
            if is_human_turn and use_gui_for_humans:
                # === LER JOGADA DA INTERFACE (input_log.txt) ===
                print(f"Aguardando jogada do interface para o Jogador {current_player}...")
                move = None
                while move is None:
                    try:
                        with open(input_path, "r", encoding="utf-8") as f:
                            lines = f.readlines()
                    except FileNotFoundError:
                        lines = []

                    if len(lines) > last_input_lines:
                        line = lines[last_input_lines].strip()
                        last_input_lines += 1
                        parts = line.split()
                        if len(parts) == 2:
                            try:
                                r = int(parts[0])
                                c = int(parts[1])
                                move = (r, c)
                            except ValueError:
                                move = None

                    if move is None:
                        time.sleep(0.05)  # espera um bocadinho e volta a ler

            else:
                # === JOGADA DO BOT OU HUMANO PELO TERMINAL (player_human clássico) ===
                start_time = time.time()
                try:
                    move = player.play(game.clone(), turn_number, game.last_move)
                except Exception as e:
                    print(f"Erro no jogador {current_player}: {e}")
                    continue

                think_time = time.time() - start_time
                # para humano, o "tempo de decisão" é só o tempo que demorou a escrever
                print(f"⏱️  Tempo de decisão: {think_time:.2f}s")

                if move is None:
                    print("Jogador não devolveu jogada. Tente novamente.")
                    continue

            # TENTAR APLICAR A JOGADA (tanto de humano como de bot)
            try:
                game.do_move(move)

                # registar jogada no log de espelho
                r, c = move
                log_file.write(f"{r} {c}\n")
                log_file.flush()

                valid_move = True
                turn_number += 1
            except ValueError as e:
                if is_human_turn and use_gui_for_humans:
                    print(f"Jogada inválida recebida da interface: {e}")
                else:
                    print(f"Jogada inválida: {e}")
                # volta ao while not valid_move

        game.display()  # mostra o tabuleiro após cada jogada válida

    # Certifica que o último estado do tabuleiro é mostrado
    print("\nEstado final do tabuleiro:")
    game.display()

    # Mensagem de vitória
    winner = game.get_winner()
    if winner == 0:
        print("\nEmpate! Nenhum vencedor.")
    else:
        if winner == 1:
            piece = f"{RED}●{RESET}"
        else:
            piece = f"{BLUE}●{RESET}"

        print(f"\n🏆 Jogador {winner} ({piece}) venceu!")

    # Fecha o ficheiro de log
    log_file.close()


if __name__ == "__main__":
    main()