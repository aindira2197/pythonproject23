def sonning_raqamlar_yigindisi(son):
    if son < 10:
        return son
    else:
        return son % 10 + sonning_raqamlar_yigindisi(son // 10)

def main():
    son = int(input("Son kiriting: "))
    yigindisi = sonning_raqamlar_yigindisi(son)
    print(f"{son} sonining raqamlar yig'indisi {yigindisi} ga teng")

def sonning_raqamlar_soni(son):
    if son < 10:
        return 1
    else:
        return 1 + sonning_raqamlar_soni(son // 10)

def sonning_raqamlari(son):
    if son < 10:
        return [son]
    else:
        return sonning_raqamlari(son // 10) + [son % 10]

def sonning_raqamlar_yigindisi_2(son):
    raqamlar = sonning_raqamlari(son)
    yigindisi = 0
    for raqam in raqamlar:
        yigindisi += raqam
    return yigindisi

def sonning_raqamlar_yigindisi_3(son):
    raqamlar = sonning_raqamlari(son)
    yigindisi = sum(raqamlar)
    return yigindisi

def test():
    son = 12345
    yigindisi = sonning_raqamlar_yigindisi(son)
    assert yigindisi == 15, f"Sonning raqamlar yig'indisi {yigindisi} ga teng, lekin {15} ga teng bo'lishi kerak"
    print("Test muvaffaqiyatli o'tdi")

if __name__ == "__main__":
    main()
    test()
    print(sonning_raqamlar_yigindisi(12345))
    print(sonning_raqamlar_yigindisi_2(12345))
    print(sonning_raqamlar_yigindisi_3(12345))
    print(sonning_raqamlar_soni(12345))