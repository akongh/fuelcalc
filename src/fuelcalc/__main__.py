def main():
    print("РАСЧЁТ РАСХОДА ТОПЛИВА\n")

    season = int(input("Зима / Лето (0 / 1): "))

    if season == 0:
        season_maessage = "ЗИМА"
        asf = 8.51
        lin = 9.32
        gor = 9.72
    else:
        season_maessage = "ЛЕТО"
        asf = 7.86
        lin = 8.67
        gor = 9.07

    print("Сезон — ", season_maessage)
    print("Коэф. для асфальта: ", asf)
    print("Коэф. для линейной: ", lin)
    print("Коэф. для города: ", gor)

    print("Пройдено км:")
    km_asf = float(input("по асфальту — "))
    km_lin = float(input("по линейной — "))
    km_gor = float(input("по городу — "))

    rashod = (km_asf * asf + km_lin * lin + km_gor * gor) / 100

    print("Общий расход топлива:", round(rashod, 0))

if __name__ == "__main__":
    main()
