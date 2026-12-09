# Soal 6: Aplikasi Kuis Pilihan Ganda
# Python 3.8+ | Tanpa library eksternal

questions = [
    ["Python", "Mudah", "Fungsi untuk menampilkan output?",
     ["input()", "print()", "show()", "echo()"], "B"],
    ["Python", "Mudah", "Tipe data bilangan desimal?",
     ["int", "str", "float", "bool"], "C"],
    ["Python", "Sedang", "Hasil dari 7 // 2?",
     ["3.5", "3", "4", "1"], "B"],
    ["Python", "Sulit", "Hasil len([1, [2, 3], 4])?",
     ["4", "2", "3", "error"], "C"],
    ["Umum TI", "Mudah", "Kepanjangan CPU?",
     ["Central Processing Unit", "Computer Personal Unit",
      "Central Program Utility", "Control Processing Unit"], "A"],
    ["Umum TI", "Sedang", "1 byte = berapa bit?",
     ["4", "8", "16", "1024"], "B"],
    ["Umum TI", "Sedang", "Protokol web yang aman?",
     ["FTP", "HTTP", "HTTPS", "SMTP"], "C"],
    ["Umum TI", "Sulit", "Bilangan biner dari 13?",
     ["1101", "1011", "1110", "1001"], "A"]
]

players = []
wrong_count = [0 for _ in questions]


def get_number(prompt, minimum, maximum):
    """Validasi input angka dan rentang."""
    while True:
        value = input(prompt).strip()
        try:
            number = int(value)
        except ValueError:
            print("Input harus berupa angka.")
            continue
        if number < minimum or number > maximum:
            print("Pilihan di luar batas.")
            continue
        return number


def show_menu():
    print("\n========== APLIKASI KUIS ==========")
    print("1. Mulai kuis")
    print("2. Papan peringkat")
    print("3. Tambah soal (admin)")
    print("4. Statistik soal (admin)")
    print("0. Keluar")


def choose_category():
    print("\nPilih kategori:")
    print("1. Python")
    print("2. Umum TI")
    print("3. Semua")
    choice = get_number("Pilihan: ", 1, 3)
    return ["Python", "Umum TI", "Semua"][choice - 1]


def get_questions(category):
    selected = []
    for index, question in enumerate(questions):
        if category == "Semua" or question[0] == category:
            selected.append((index, question))
    return selected


def calculate_points(level, correct):
    if correct:
        if level == "Mudah":
            return 10
        elif level == "Sedang":
            return 20
        else:
            return 30
    if level == "Sulit":
        return -10
    return 0


def get_grade(percentage):
    if percentage >= 85:
        return "Luar Biasa"
    elif percentage >= 70:
        return "Bagus"
    elif percentage >= 50:
        return "Cukup"
    return "Perlu Belajar Lagi"


def show_question(number, question, score):
    print("\n-----------------------------------")
    print("Soal", number, "| Kategori:", question[0], "| Level:", question[1])
    print(question[2])
    for index, option in enumerate(question[3]):
        print(chr(65 + index) + ".", option)
    print("Skor sementara:", score)


def ask_answer():
    while True:
        answer = input("Jawaban (A/B/C/D) atau L untuk lewati: ").strip().upper()
        if answer in ["A", "B", "C", "D", "L"]:
            return answer
        print("Jawaban tidak valid. Masukkan A, B, C, D, atau L.")
        continue


def run_quiz():
    name = input("\nMasukkan nama: ").strip()
    while name == "":
        print("Nama tidak boleh kosong.")
        name = input("Masukkan nama: ").strip()

    category = choose_category()
    selected = get_questions(category)
    score = 0
    correct_total = 0
    streak = 0
    skipped = 0
    total = len(selected)

    for number, item in enumerate(selected, start=1):
        original_index, question = item
        show_question(number, question, score)

        while True:
            answer = ask_answer()
            if answer == "L" and skipped >= 2:
                print("Jatah melewati soal sudah habis. Jawab soal ini.")
                continue
            break

        if answer == "L":
            skipped += 1
            streak = 0
            print("DILEWATI. Kunci jawaban:", question[4])
            continue

        if answer == question[4]:
            correct_total += 1
            gained = calculate_points(question[1], True)
            score += gained
            streak += 1
            print("BENAR! +", gained, "poin.")
            if streak == 3:
                score += 15
                print("Bonus beruntun +15 poin!")
                streak = 0
        else:
            gained = calculate_points(question[1], False)
            score += gained
            wrong_count[original_index] += 1
            streak = 0
            if gained < 0:
                print("SALAH!", gained, "poin.")
            else:
                print("SALAH! +0 poin.")
        print("Kunci jawaban:", question[4], "| Skor:", score)

    percentage = (correct_total / total * 100) if total > 0 else 0
    grade = get_grade(percentage)
    print("\n========== HASIL KUIS ==========")
    print("Nama:", name)
    print("Kategori:", category)
    print("Skor:", score)
    print("Benar:", str(correct_total) + "/" + str(total))
    print("Persentase: {:.1f}%".format(percentage))
    print("Predikat:", grade)
    players.append([name, category, score, correct_total, total])


def sort_players():
    # Bubble sort manual, tanpa sort() atau sorted().
    result = players[:]
    for i in range(len(result)):
        for j in range(0, len(result) - i - 1):
            if result[j][2] < result[j + 1][2]:
                result[j], result[j + 1] = result[j + 1], result[j]
    return result


def show_leaderboard():
    print("\n========== PAPAN PERINGKAT ==========")
    if len(players) == 0:
        print("Belum ada pemain.")
        return
    ranking = sort_players()
    print("{:<5} {:<18} {:<12} {:<8} {}".format(
        "No", "Nama", "Kategori", "Skor", "Benar"))
    for index, player in enumerate(ranking[:5], start=1):
        print("{:<5} {:<18} {:<12} {:<8} {}/{}".format(
            index, player[0], player[1], player[2], player[3], player[4]))


def admin_login():
    attempts = 0
    while attempts < 3:
        pin = input("Masukkan PIN admin: ")
        if pin == "admin123":
            return True
        attempts += 1
        print("PIN salah. Sisa percobaan:", 3 - attempts)
    print("Terlalu banyak percobaan. Kembali ke menu utama.")
    return False


def add_question():
    print("\n========== TAMBAH SOAL ==========")
    category_choice = get_number("Kategori (1 Python, 2 Umum TI): ", 1, 2)
    category = "Python" if category_choice == 1 else "Umum TI"

    print("Level: 1 Mudah, 2 Sedang, 3 Sulit")
    level_choice = get_number("Pilih level: ", 1, 3)
    level = ["Mudah", "Sedang", "Sulit"][level_choice - 1]

    question_text = input("Teks soal: ").strip()
    while question_text == "":
        print("Soal tidak boleh kosong.")
        question_text = input("Teks soal: ").strip()

    options = []
    for letter in ["A", "B", "C", "D"]:
        option = input("Pilihan " + letter + ": ").strip()
        while option == "":
            print("Pilihan tidak boleh kosong.")
            option = input("Pilihan " + letter + ": ").strip()
        options.append(option)

    while True:
        answer = input("Kunci jawaban (A-D): ").strip().upper()
        if answer in ["A", "B", "C", "D"]:
            break
        print("Kunci harus A, B, C, atau D.")
    questions.append([category, level, question_text, options, answer])
    wrong_count.append(0)
    print("Soal berhasil ditambahkan.")


def show_statistics():
    print("\n========== STATISTIK SOAL ==========")
    if len(questions) == 0:
        print("Belum ada soal.")
        return
    highest_index = 0
    for index, question in enumerate(questions):
        print("Soal", index + 1, "| Salah:", wrong_count[index], "|", question[2])
        if wrong_count[index] > wrong_count[highest_index]:
            highest_index = index
    if wrong_count[highest_index] == 0:
        print("Belum ada jawaban salah.")
    else:
        print("Paling sering salah: Soal", highest_index + 1,
              '"' + questions[highest_index][2] + '"',
              "(", wrong_count[highest_index], "kali )")


def admin_menu(action):
    if not admin_login():
        return
    if action == 3:
        add_question()
    elif action == 4:
        show_statistics()


def main():
    while True:
        show_menu()
        choice = get_number("Pilih menu: ", 0, 4)
        if choice == 1:
            run_quiz()
        elif choice == 2:
            show_leaderboard()
        elif choice == 3:
            admin_menu(3)
        elif choice == 4:
            admin_menu(4)
        elif choice == 0:
            print("Terima kasih sudah menggunakan aplikasi kuis.")
            break


if __name__ == "__main__":
    main()