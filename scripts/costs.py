def bereken_terugverdientijd(kosten_pv, besparing_per_jaar):
    return kosten_pv / besparing_per_jaar

kosten_pv = aantal_pv * 500  # Stel: €500 per paneel
besparing_per_jaar = 500  # Stel: jaarlijkse besparing
terugverdientijd = bereken_terugverdientijd(kosten_pv, besparing_per_jaar)

print(f"Terugverdientijd: {terugverdientijd:.1f} jaar")
