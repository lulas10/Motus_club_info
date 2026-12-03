from pathlib import Path


directory = Path(__file__).parent

final_file = directory / "final.txt"
final_text = final_file.read_text(encoding="utf-8")
existing_words = {
    line.strip().casefold()
    for line in final_text.splitlines()
    if line.strip()
}
new_words = []
alphabet = list('abcdefghijklmnopqrstuvwxyz')

for source_name in ("1.txt", "2.txt", "3.txt"):
    source_file = directory / source_name
    for line in source_file.read_text(encoding="utf-8").splitlines():
        word = line.strip()
        oui = True
        normalized_word = word.casefold()
        if len(word) == 5 and normalized_word not in existing_words:
            for letter in word:
                if letter not in alphabet:
                    oui = False
            if oui:
                existing_words.add(normalized_word)
                new_words.append(word)

if new_words:
    with final_file.open("a", encoding="utf-8", newline="") as output:
        if final_text and not final_text.endswith(("\n", "\r")):
            output.write("\n")
        output.write(
            "\n".join(sorted(new_words, key=lambda word: (word.casefold(), word)))
            + "\n"
        )
