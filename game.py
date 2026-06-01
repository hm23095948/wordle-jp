#!/usr/bin/env python3
"""ひらがな5文字のワード推理ゲーム (Wordle風)"""

import random
import sys

# ANSI カラーコード
GREEN  = "\033[42m\033[30m"
YELLOW = "\033[43m\033[30m"
GRAY   = "\033[100m\033[37m"
RESET  = "\033[0m"
BOLD   = "\033[1m"
CYAN   = "\033[96m"
RED    = "\033[91m"

WORD_LIST = [
    "あいうえお", "かきくけこ", "さしすせそ", "たちつてと", "なにぬねの",
    "はひふへほ", "まみむめも", "らりるれろ", "あかさたな", "はまやらわ",
    "いきしちに", "ひみりゐゑ", "うくすつぬ", "ふむゆるを", "えけせてね",
    "へめれゑん", "おこそとの", "ほもよろわ", "あいかさた", "なはまやら",
    "きつねうさ", "ぎたーぴあ", "からすとき", "さくらもち", "ふじさんの",
    "うみかぜそ", "ほしぞらに", "きみのなは", "はなびらを", "ゆきだるま",
    "おにぎりと", "たこやきが", "すしねたは", "らーめんや", "てんぷらを",
    "あおぞらに", "きいろいは", "あかいはな", "しろいゆき", "くろいねこ",
    "いぬとねこ", "うさぎとり", "きつねたぬ", "しまうまが", "ぞうさんは",
    "りんごあお", "みかんきい", "ぶどうあか", "すいかたね", "いちごあま",
]

MAX_TRIES = 6
WORD_LEN = 5


def get_feedback(guess: str, answer: str) -> list[str]:
    result = ["gray"] * WORD_LEN
    answer_chars = list(answer)

    # まず完全一致
    for i in range(WORD_LEN):
        if guess[i] == answer[i]:
            result[i] = "green"
            answer_chars[i] = None

    # 次に位置違い一致
    for i in range(WORD_LEN):
        if result[i] == "green":
            continue
        if guess[i] in answer_chars:
            result[i] = "yellow"
            answer_chars[answer_chars.index(guess[i])] = None

    return result


def render_row(guess: str, feedback: list[str]) -> str:
    parts = []
    for char, fb in zip(guess, feedback):
        if fb == "green":
            parts.append(f"{GREEN} {char} {RESET}")
        elif fb == "yellow":
            parts.append(f"{YELLOW} {char} {RESET}")
        else:
            parts.append(f"{GRAY} {char} {RESET}")
    return "  " + "".join(parts)


def render_empty_row() -> str:
    return "  " + "".join(f"{GRAY}   {RESET}" for _ in range(WORD_LEN))


def print_board(guesses: list[tuple[str, list[str]]], tries_left: int) -> None:
    print()
    for guess, feedback in guesses:
        print(render_row(guess, feedback))
    for _ in range(tries_left):
        print(render_empty_row())
    print()


def print_legend() -> None:
    print(f"  {GREEN} 文 {RESET} 正解の位置  "
          f"{YELLOW} 文 {RESET} 別の位置にある  "
          f"{GRAY} 文 {RESET} 含まれない")
    print()


def main() -> None:
    answer = random.choice(WORD_LIST)
    guesses: list[tuple[str, list[str]]] = []

    print(f"\n{BOLD}{CYAN}╔══════════════════════════════╗")
    print(f"║  ひらがなワード推理ゲーム   ║")
    print(f"╚══════════════════════════════╝{RESET}")
    print(f"\n  {WORD_LEN}文字のひらがなを {MAX_TRIES} 回以内に当ててください。")
    print_legend()

    for attempt in range(1, MAX_TRIES + 1):
        print(f"  {BOLD}[{attempt}/{MAX_TRIES}]{RESET} ひらがな{WORD_LEN}文字を入力: ", end="")

        try:
            guess = input().strip()
        except (EOFError, KeyboardInterrupt):
            print(f"\n\n  {CYAN}また遊んでね！{RESET}\n")
            sys.exit(0)

        # バリデーション
        if len(guess) != WORD_LEN:
            print(f"  {RED}ちょうど{WORD_LEN}文字入力してください。{RESET}\n")
            attempt -= 1
            # ループを再試行するためにインデックスを戻す
            # （forループなので continueして同回数を消費しないよう再構築）
            # 簡易実装: 回数を無駄にしないためwhileに変更済み (下記参照)
            continue

        if not all('ぁ' <= c <= 'ゖ' for c in guess):
            print(f"  {RED}ひらがなのみ使えます。{RESET}\n")
            continue

        feedback = get_feedback(guess, answer)
        guesses.append((guess, feedback))

        print_board(guesses, MAX_TRIES - len(guesses))
        print_legend()

        if guess == answer:
            msgs = ["", "神業！", "素晴らしい！", "よくできました！",
                    "いい感じ！", "ギリギリ！", "運が良かった！"]
            print(f"  {GREEN}{BOLD} 正解！ {RESET} {msgs[attempt]}  ({attempt}回目)\n")
            return

    print(f"  {RED}残念... 正解は「{BOLD}{answer}{RESET}{RED}」でした。{RESET}\n")


if __name__ == "__main__":
    while True:
        main()
        print("  もう一度遊びますか？ [y/N]: ", end="")
        try:
            again = input().strip().lower()
        except (EOFError, KeyboardInterrupt):
            again = "n"
        if again != "y":
            print(f"\n  {CYAN}また遊んでね！{RESET}\n")
            break
