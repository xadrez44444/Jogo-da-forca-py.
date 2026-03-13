import os

def limpar_tela():
    # Limpa o terminal para o jogo ficar mais organizado
    os.system('cls' if os.name == 'nt' else 'clear')

def jogar():
    palavra_secreta = "COMPUTADOR"
    letras_acertadas = ["_" for _ in palavra_secreta]
    
    erros = 0
    max_tentativas = 6
    chutes_feitos = []

    while True:
        limpar_tela()
        print("=" * 20)
        print("  JOGO DA FORCA  ")
        print("=" * 20)
        
        print(f"\nPalavra: {' '.join(letras_acertadas)}")
        print(f"Erros: {erros}/{max_tentativas}")
        print(f"Letras já tentadas: {', '.join(chutes_feitos)}")

        if "_" not in letras_acertadas:
            print("\n✨ Parabéns! Você decifrou a máquina! ✨")
            break
        if erros >= max_tentativas:
            print(f"\nSISTEMA REINICIADO. Você perdeu! A palavra era: {palavra_secreta}")
            break

        chute = input("\nDigite uma letra: ").strip().upper()

        if not chute or len(chute) > 1:
            continue
        
        if chute in chutes_feitos:
            print("Você já tentou essa letra!")
            input("Pressione Enter para continuar...")
            continue

        chutes_feitos.append(chute)

        if chute in palavra_secreta:
            for i, letra in enumerate(palavra_secreta):
                if chute == letra:
                    letras_acertadas[i] = letra
        else:
            erros += 1

if __name__ == "__main__":
    jogar()
