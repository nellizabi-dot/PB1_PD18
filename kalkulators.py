"""
PB1_PD18 – Kalkulators (vienkārša funkcija testēšanai ar CI)
Autors: Nelli Zabiņako
"""

def saskaitit(a: int, b: int) -> int:
    """Atgriež divu skaitļu summu."""
    return a + b


if __name__ == "__main__":
    # Īss manuāls tests (nav obligāts, bet noderīgs)
    print("Piemērs: 2 + 3 =", saskaitit(2, 3))