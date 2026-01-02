#---------------INR Currency Converter Top 20 country-----------------



def calc_usd(n):
    INR_val = n * 89.26
    print(n, "USD =", INR_val, "INR")
    return INR_val

def calc_cad(n):
    INR_val = n * 63.53
    print(n, "CAD =", INR_val, "INR")
    return INR_val

def calc_eur(n):
    INR_val = n * 52.8676
    print(n, "EUR =", INR_val, "INR")
    return INR_val

def calc_gbp(n):
    INR_val = n * 113.59
    print(n, "GBP =", INR_val, "INR")
    return INR_val

def calc_nzd(n):
    INR_val = n * 50.59
    print(n, "NZD =", INR_val, "INR")
    return INR_val

def calc_aud(n):
    INR_val = n * 58.90
    print(n, "AUD =", INR_val, "INR")
    return INR_val

def calc_jpy(n):
    INR_val = n * 0.57
    print(n, "JPY =", INR_val, "INR")
    return INR_val

def calc_cny(n):
    INR_val = n * 11.40
    print(n, "CNY =", INR_val, "INR")
    return INR_val

def calc_sgd(n):
    INR_val = n * 61.70
    print(n, "SGD =", INR_val, "INR")
    return INR_val

def calc_chf(n):
    INR_val = n * 102.70
    print(n, "CHF =", INR_val, "INR")
    return INR_val

def calc_hkd(n):
    INR_val = n * 11.45
    print(n, "HKD =", INR_val, "INR")
    return INR_val

def calc_sar(n):
    INR_val = n * 23.78
    print(n, "SAR =", INR_val, "INR")
    return INR_val

def calc_qar(n):
    INR_val = n * 24.50
    print(n, "QAR =", INR_val, "INR")
    return INR_val

def calc_omr(n):
    INR_val = n * 232.29
    print(n, "OMR =", INR_val, "INR")
    return INR_val

def calc_kwd(n):
    INR_val = n * 290.45
    print(n, "KWD =", INR_val, "INR")
    return INR_val

def calc_aed(n):
    INR_val = n * 24.30
    print(n, "AED =", INR_val, "INR")
    return INR_val

def calc_thb(n):
    INR_val = n * 2.60
    print(n, "THB =", INR_val, "INR")
    return INR_val

def calc_rub(n):
    INR_val = n * 0.98
    print(n, "RUB =", INR_val, "INR")
    return INR_val

def calc_krw(n):
    INR_val = n * 0.067
    print(n, "KRW =", INR_val, "INR")
    return INR_val

def calc_myr(n):
    INR_val = n * 18.50
    print(n, "MYR =", INR_val, "INR")
    return INR_val



# ----------------------------PRINT-------------------------------------


print("------------- TOP 20 COUNTRY  CURRENCY CONVERTER -------------")
print("1. USD - United States")
print("2. CAD - Canada")
print("3. EUR - European Union")
print("4. GBP - United Kingdom")
print("5. NZD - New Zealand")
print("6. AUD - Australia")
print("7. JPY - Japan")
print("8. CNY - China")
print("9. SGD - Singapore")
print("10. CHF - Switzerland")
print("11. HKD - Hong Kong")
print("12. SAR - Saudi Arabia")
print("13. QAR - Qatar")
print("14. OMR - Oman")
print("15. KWD - Kuwait")
print("16. AED - UAE")
print("17. THB - Thailand")
print("18. RUB - Russia")
print("19. KRW - South Korea")
print("20. MYR - Malaysia")

choice = input("Enter choice (1 to 20): ")
n = float(input("Enter Number : "))


#-----------------------------CHOICE---------------------------------

if choice == "1":
    print(calc_usd(n))
elif choice == "2":
    print(calc_cad(n))
elif choice == "3":
    print(calc_eur(n))
elif choice == "4":
    print(calc_gbp(n))
elif choice == "5":
    print(calc_nzd(n))
elif choice == "6":
    print(calc_aud(n))
elif choice == "7":
    print(calc_jpy(n))
elif choice == "8":
    print(calc_cny(n))
elif choice == "9":
    print(calc_sgd(n))
elif choice == "10":
    print(calc_chf(n))
elif choice == "11":
    print(calc_hkd(n))
elif choice == "12":
    print(calc_sar(n))
elif choice == "13":
    print(calc_qar(n))
elif choice == "14":
    print(calc_omr(n))
elif choice == "15":
    print(calc_kwd(n))
elif choice == "16":
    print(calc_aed(n))
elif choice == "17":
    print(calc_thb(n))
elif choice == "18":
    print(calc_rub(n))
elif choice == "19":
    print(calc_krw(n))
elif choice == "20":
    print(calc_myr(n))
else:
    print("Invalid Choice!")


print("sjkfhs")