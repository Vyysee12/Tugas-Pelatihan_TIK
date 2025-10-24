import time
import random

# ===============================
# 📁 Data Handling
# ===============================

def load_data():
    """Baca data dari file"""
    try:
        with open("player_data.txt", "r") as f:
            data = f.read().splitlines()
            if len(data) < 4:
                # Kalau file ada tapi isinya gak lengkap, isi ulang default
                raise ValueError("Data tidak lengkap")
            name = data[0]
            character = data[1]
            xp = int(data[2])
            level = int(data[3])
            return {"name": name, "character": character, "xp": xp, "level": level}
    except (FileNotFoundError, ValueError):
        # Buat data default kalau belum ada file atau datanya rusak
        default_data = {"name": "", "character": "", "xp": 0, "level": 1}
        with open("player_data.txt", "w") as f:
            f.write("\n\n0\n1")  # 4 baris kosong supaya gak error lagi T-T
        return default_data


def save_data(data):
    """Simpan data ke file"""
    with open("player_data.txt", "w") as f:
        f.write(f"{data['name']}\n{data['character']}\n{data['xp']}\n{data['level']}")


# ===============================
# 🧬 Sistem Karakter
# ===============================

characters = {
    "1": {"name": " Peneliti", "bonus": 1.2, "desc": "Dapat XP lebih saat main mini game!"},
    "2": {"name": " Petualang", "bonus": 1.3, "desc": "Dapat XP ekstra saat menyelesaikan tugas!"},
    "3": {"name": " Pelajar", "bonus": 1.1, "desc": "Dapat XP tambahan dari Pomodoro!"}
}

def choose_character():
    print("\n=== Pilih Karakter ===")
    for k, v in characters.items():
        print(f"{k}. {v['name']} - {v['desc']}")
    while True:
        choice = input("Pilih karakter (1-3): ")
        if choice in characters:
            selected = characters[choice]
            print(f"Kamu memilih {selected['name']}!")
            return selected
        else:
            print("Pilihan tidak valid!")


# ===============================
# ⚔️ Sistem Gamifikasi
# ===============================

def xp_needed(level):
    return 50 + (level - 1) * 20


def add_xp(data, amount):
    data["xp"] += int(amount)
    print(f"+{int(amount)} XP didapat! (Total XP: {data['xp']})")

    while data["xp"] >= xp_needed(data["level"]):
        data["xp"] -= xp_needed(data["level"])
        data["level"] += 1
        print(f"🎉 LEVEL UP! Sekarang kamu level {data['level']}!")
        show_achievement(data)
    return data


def show_achievement(data):
    if data["level"] == 3:
        print("🏅 Achievement Unlocked: Produktif Pemula!")
    elif data["level"] == 5:
        print("🔥 Achievement Unlocked: Pejuang Fokus!")
    elif data["level"] == 10:
        print("👑 Achievement Unlocked: Master of Discipline!")


# ===============================
# 📋 Sistem Tugas
# ===============================

def add_task():
    task = input("Masukkan nama tugas: ")
    with open("tasks.txt", "a") as f:
        f.write(task + "\n")
    print(f"Tugas '{task}' ditambahkan!")


def show_tasks():
    try:
        with open("tasks.txt", "r") as f:
            tasks = f.readlines()
        if not tasks:
            print("Belum ada tugas.")
        else:
            print("\nDaftar Tugas:")
            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task.strip()}")
    except FileNotFoundError:
        print("Belum ada tugas.")


def complete_task(data):
    try:
        with open("tasks.txt", "r") as f:
            tasks = f.readlines()

        if not tasks:
            print("Belum ada tugas untuk diselesaikan.")
            return data

        show_tasks()
        num = int(input("Nomor tugas yang selesai: "))
        if 0 < num <= len(tasks):
            task_name = tasks.pop(num - 1)
            with open("tasks.txt", "w") as f:
                f.writelines(tasks)
            print(f"Tugas '{task_name.strip()}' selesai! 💪")

            base_xp = random.randint(10, 30)
            bonus = 1.3 if data["character"] == "⚔️ Petualang" else 1.0
            gained_xp = base_xp * bonus
            data = add_xp(data, gained_xp)
        else:
            print("Nomor tidak valid.")
    except (FileNotFoundError, ValueError):
        print("Terjadi kesalahan.")
    return data


# ===============================
# 🧪 Mini Game: Tebak Unsur Kimia
# ===============================

elements = {
    "H": "Hidrogen",
    "He": "Helium",
    "Li": "Litium",
    "Be": "Berilium",
    "B": "Boron",
    "C": "Karbon",
    "N": "Nitrogen",
    "O": "Oksigen",
    "F": "Fluorin",
    "Ne": "Neon",
    "Na": "Natrium",
    "Mg": "Magnesium",
    "Al": "Aluminium",
    "Si": "Silikon",
    "P": "Fosfor",
    "S": "Belerang",
    "Au": "Emas",
    "Cu": "Tembaga",
    "Ge": "Germanium",
    "Pb": "Timbal",
    "W": "Tungsten",
    "Xe": "Xenon",
    "Fe": "Besi",
    "Sc": "Skandium",
    "Ti": "Titanium",
    "V": "Vanadium",
    "Cr": "Kromium",
    "Mn": "Mangan",
    "Co": "Kobalt",
    "Ni": "Nikel",
    "Zn": "Zinc",
    "Ga": "Galium",
    "As": "Arsen",
    "Se": "Selenium",
    "Br": "Bromin",
    "Kr": "Kripton",
    "Rb": "Rubidium",
    "Sr": "Strontium",
    "Y": "Itrium",
    "Zr": "Zirkonium",
    "Nb": "Niobium",
    "Mb": "Molibdenium",
    "Tc": "Teknetium",
    "Ru": "Rutenium",
    "Rh": "Rodium",
    "Pd": "Paladium",
    "Ag": "Perak",
    "Cd": "Kadmium",
    "In": "Indium",
    "Sn": "Tin",
    "Sb": "Antimon",
    "Te": "Telurium",
    "I": "Iodin",
    "Cl": "Klorin",
    "Ar": "Argon",
    "K": "Kalium",
    "Ca": "Kalsium"
}

def periodic_quiz(data):
    print("\n🧪 Mini Game: Tebak Unsur Periodik!")
    print("Kamu akan diberi simbol unsur, tebak nama unsurnya!")
    score = 0
    for i in range(5):  # 5 soal
        symbol, name = random.choice(list(elements.items()))
        answer = input(f"{i+1}. Apa nama unsur dengan simbol '{symbol}'? ").strip().capitalize()
        if answer == name:
            print("✅ Benar!")
            score += 1
        else:
            print(f"❌ Salah! Jawaban benar: {name}")

    base_xp = score * 15
    bonus = 1.2 if data["character"] == "🧠 Peneliti" else 1.0
    gained_xp = base_xp * bonus
    print(f"\n🎯 Kamu dapat {score} benar dari 5. Bonus {int(gained_xp)} XP!")
    data = add_xp(data, gained_xp)
    return data


# ===============================
#  Pomodoro Timer
# ===============================

def pomodoro_timer(data):
    print("\n🍅 Pomodoro Mode (25 menit fokus + 5 menit istirahat)")
    try:
        menit_fokus = int(input("Masukkan durasi fokus (menit, default 25): ") or 25)
        menit_istirahat = int(input("Masukkan durasi istirahat (menit, default 5): ") or 5)
        print(f"Mulai fokus selama {menit_fokus} menit... ⏳")

        for i in range(menit_fokus, 0, -1):
            print(f"Fokus tersisa: {i} menit", end="\r")
            time.sleep(60)  # Ubah ke 60 kalau mau real-time (ini cuma 1 detik per menit)

        print("\n✅ Sesi fokus selesai! Waktunya istirahat 😌")
        time.sleep(2)
        print(f"Istirahat selama {menit_istirahat} menit...")

        for i in range(menit_istirahat, 0, -1):
            print(f"Istirahat tersisa: {i} menit", end="\r")
            time.sleep(60)

        bonus = 1.1 if data["character"] == "📚 Pelajar" else 1.0
        gained_xp = 20 * bonus
        print("\n🎉 Sesi Pomodoro selesai! Kamu dapat bonus XP!")
        data = add_xp(data, gained_xp)

    except ValueError:
        print("Masukkan angka yang valid.")
    return data

# ===============================
#  Tambah Player
# ===============================

def add_new_player(choose_character):
    name = input("Masukkan nama pemain baru: ")
    char = choose_character()
    xp = 0
    level = 1

    # simpan ke daftar pemain
    with open("players.txt", "a", encoding="utf-8") as f:
        f.write(f"{name}\n{char['name']}\n{xp}\n{level}\n")

    print(f"Player {name} berhasil ditambahkan!")


def load_all_players():
    players = []
    try:
        with open("players.txt", "r", encoding="utf-8") as f:
            lines = [l.strip() for l in f.readlines() if l.strip()]  # hapus baris kosong

        for i in range(0, len(lines), 4):
            # pastikan blok lengkap (4 baris)
            if i + 3 < len(lines):
                players.append({
                    "name": lines[i],
                    "character": lines[i+1],
                    "xp": int(lines[i+2]),
                    "level": int(lines[i+3])
                })

    except FileNotFoundError:
        print("Belum ada data pemain.")
    return players

def update_player_in_list(updated_player):
    players = load_all_players()
    found = False

    for p in players:
        if p["name"] == updated_player["name"]:
            p["xp"] = updated_player["xp"]
            p["level"] = updated_player["level"]
            found = True
            break

    if found:
        with open("players.txt", "w", encoding="utf-8") as f:
            for p in players:
                f.write(f"{p['name']}\n{p['character']}\n{p['xp']}\n{p['level']}\n")

def change_active_player():
    players = load_all_players()
    if not players:
        print("Belum ada pemain untuk dipilih.")
        return None

    print("\n=== Ganti Pemain Aktif ===")
    for i, p in enumerate(players, start=1):
        print(f"{i}. {p['name']} ({p['character']}) - Lv {p['level']}")

    try:
        choice = int(input("Pilih nomor pemain: "))
        if 1 <= choice <= len(players):
            selected = players[choice - 1]
            with open("player_data.txt", "w", encoding="utf-8") as f:
                f.write(f"{selected['name']}\n{selected['character']}\n{selected['xp']}\n{selected['level']}")
            print(f"Sekarang pemain aktif: {selected['name']} ({selected['character']})")
            return selected
        else:
            print("Nomor tidak valid.")
    except ValueError:
        print("Masukkan angka yang valid.")
    return None

def update_player_in_list(updated_data):
    players = load_all_players()
    found = False
    for p in players:
        if p["name"] == updated_data["name"]:
            p["xp"] = updated_data["xp"]
            p["level"] = updated_data["level"]
            found = True
            break

    # tulis ulang semua data pemain ke file
    with open("players.txt", "w", encoding="utf-8") as f:
        for p in players:
            f.write(f"{p['name']}\n{p['character']}\n{p['xp']}\n{p['level']}\n")

    if found:
        print("Data pemain diperbarui di daftar semua pemain.")
    else:
        print("Pemain aktif belum terdaftar di daftar semua pemain.")

# ===============================
# 🧠 Program Utama
# ===============================

def main():
    print("🎮 Selamat datang di Arcanify! ⚗️")
    data = load_data()

    if data["name"] == "":
        name = input("Masukkan nama pemain: ")
        char = choose_character()
        data["name"] = name
        data["character"] = char["name"]
        save_data(data)
        print(f"Halo {name}, kamu adalah {char['name']}! Selamat memulai perjalananmu!")

    while True:
        print("\n============ MENU UTAMA ============")
        print("Apa yang ingin kamu lakukan hari ini?")
        print("1. Tambah Tugas")
        print("2. Lihat Tugas")
        print("3. Selesaikan Tugas")
        print("4. Main Mini Game Kimia (asik woy)")
        print("5. Pomodoro Timer (belajar time )")
        print("6. Profil")
        print("0. Keluar")

        pilihan = input("Pilih menu (1-6): ")

        if pilihan == "1":
            add_task()

        elif pilihan == "2":
            show_tasks()

        elif pilihan == "3":
            data = complete_task(data)
            save_data(data)
            update_player_in_list(data)

        elif pilihan == "4":
            data = periodic_quiz(data)
            save_data(data)
            update_player_in_list(data)

        elif pilihan == "5":
            data = pomodoro_timer(data)
            save_data(data)
            update_player_in_list(data)

        elif pilihan == "6":
            print("\n==== MENU ====")
            print("1. Lihat Profil Pemain")
            print("2. Tambah Player Baru")
            print("3. Lihat Semua Pemain")
            print("4. Ganti Pemain")
            
            h = input("Pilih Menu (1-4): ")

            if h == "1":
             print(f"\n👤 Nama: {data['name']}")
             print(f"🎭 Karakter: {data['character']}")
             print(f"⭐ Level: {data['level']}")
             print(f"⚡ XP: {data['xp']} / {xp_needed(data['level'])}")
             return pilihan

            elif h == "2":
             add_new_player(choose_character)
             return pilihan

            elif h == "3":
             players = load_all_players()
             if not players:
                 print(" Belum ada pemain terdaftar.")
             else:
                 for i, p in enumerate(players, start=1):
                     print(f"\nPlayer {i}:")
                     print(f"Nama     : {p['name']}")
                     print(f"Karakter : {p['character']}")
                     print(f"XP       : {p['xp']}")
                     print(f"Level    : {p['level']}")
                     return pilihan

            elif h == "4":
                selected = change_active_player()
                if selected:
                    data = selected  # ubah data aktif ke pemain terpilih
                    return pilihan
        
        elif pilihan == "0":
            print(f"Sampai jumpa, {data['name']}! Tetap semangat Yh XD")
            break

        else:
            print("Pilihan tidak valid!")


if __name__ == "__main__":
    main()
