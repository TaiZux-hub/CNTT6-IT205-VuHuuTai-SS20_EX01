player_list = [
    ("Faker", "10", "2", "8"),
    ("ShowMaker", "15", "0", "10"),
    ("Chovy", "12", "ba", "5")
]

def count_kda(kills, deaths, assits):
    kda = (kills + assits) / deaths
    return kda  

def display_kda_ranking(player_list):
    print("--- BANG XEP HANG KDA ---")
    for players in player_list:
        name = players[0]
        kills = players[1]
        deaths = players[2]
        assits= players[3]

        try:
            kills = int(kills)
            deaths = int(deaths)
            assits = int(assits)

            kda = count_kda(kills, deaths, assits)

            print(f"{name}: KDA = {kda}")

        except ZeroDivisionError:
            print(f"{name}: KDA hoan hao (perfect game)")
            continue

        except ValueError:
            print(f"{name}: Loi du lieu khong hop le!")
            continue

display_kda_ranking(player_list)