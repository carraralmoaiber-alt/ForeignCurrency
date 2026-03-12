#Foreign Currency by Carrar Aalmoaiber

import locale
from UserInput import UserInput as UI

def main():

    result = locale.setlocale(locale.LC_ALL, "")
    if result == "C" or result.startswith("C/"):
        try:
            locale.setlocale(locale.LC_ALL, "en_US.UTF-8")
        except Exception:
            locale.setlocale(locale.LC_ALL, "en_US")

    print("Welcome to the Foreign Currency Calculator.")

    cabrev, cfull = getCurrencies()
    rates = getRates(cabrev)
    doValuation(cabrev, cfull, rates)

    print("Thanks for using the Foreign Currency Calculator!")


def getCurrencies():

    cabrev, cfull = [], []

    num = UI.getValue("How many currencies will you be using (1 or more): ", "i", 1)
    print()  # spacing like your sample

    for i in range(num):
        while True:
            abbr = input(f"Enter abbreviation for currency #{i+1}: ").strip().upper()
            if len(abbr) == 3 and abbr.isalpha():
                break
            print("Abbreviation must be exactly 3 letters (e.g., USD).")
        name = input(f"Enter full name for {abbr}: ").strip()
        cabrev.append(abbr)
        cfull.append(name)
        print()  # light spacing between entries

    return cabrev, cfull


def getRates(cabrev):

    print("Please enter the currency rates per US $")
    rates = []
    for abbr in cabrev:
        rate = UI.getValue(f"{abbr}: ", "f", 0.0)
        while rate == 0.0:
            print(f"Exchange rate for {abbr} cannot be zero.")
            rate = UI.getValue(f"{abbr}: ", "f", 0.0)
        rates.append(rate)
    print()  # match sample’s extra line after the block
    return rates

# ──────────────────────────────────────────────────────────────────────────────
def doValuation(cabrev, cfull, rates):

    n = len(cabrev)
    totunits = [0] * n
    totcval  = [0.0] * n
    grandtot = 0.0

    choice = getChoice(cabrev)
    while choice != 0:
        cval = 0.0


        if (n < 9 and choice == 9) or (n >= 9 and choice == -1):
            print()
            rates[:] = getRates(cabrev)
        elif 1 <= choice <= n:
            idx = choice - 1
            # Use the exact phrasing/spacing style from the sample
            qty = UI.getValue(f"\nHow many {cfull[idx]} are you buying? ", "i", 0)
            cval = qty * rates[idx]
            print(f"{qty} {cfull[idx]} has a value of {locale.currency(cval, grouping=True)}")
            totunits[idx] += qty
            totcval[idx]  += cval
        else:
            print("Unable to process menu choice " + str(choice))

        grandtot += cval
        choice = getChoice(cabrev)


    print()
    for abbr, units, val in zip(cabrev, totunits, totcval):
        print(f"{abbr}: {units} units for a value of {locale.currency(val, grouping=True)}")
    print(f"The total of all currency purchased was {locale.currency(grandtot, grouping=True)}")


def getChoice(cabrev):

    parts = [f"{i+1}={cabrev[i]}" for i in range(len(cabrev))]
    if len(cabrev) >= 9:
        parts.append("-1=New Rates")
        min_val, max_val = -1, len(cabrev)  # allow -1..n
    else:
        parts.append("9=New Rates")
        min_val, max_val = 0, max(9, len(cabrev))  # allow 0..9 per classic UI
    parts.append("0=Quit")
    menu = "\nCurrency? (" + ", ".join(parts) + "): "
    return UI.getValue(menu, "i", min_val, max_val)


if __name__ == "__main__":
    main()

