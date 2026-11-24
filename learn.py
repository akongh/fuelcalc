print("Рассчёт расхода топлива\n")

season = input("ЗИМА — 0, ЛЕТО — 1:")

if season == int("0"):
    season_maessage = "Сезон — ЗИМА"
    asf = 8.51
    lin = 9.32
    gor = 9.72
else:
    season_maessage = "Сезон — ЛЕТО"
    asf = 7.86
    lin = 8.67
    gor = 9.07

print("Сезон —", season_maessage)
print("Коэф. для асфальта:", asf)
print("Коэф. для линейной:", lin)
print("Коэф. для города:", gor)

km_asf = input("КМ по асфальту:")
km_lin = input("КМ по линейной:")
km_gor = input("КМ по городу:")

rashod = int(km_asf) * asf + int(km_lin) * lin + int(km_gor) * gor

print("Общий расход топлива:", round(rashod / 100, 0))
