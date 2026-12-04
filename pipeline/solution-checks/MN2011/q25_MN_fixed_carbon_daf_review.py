# Review check, GATE 2011 MN Q.25: FC on dry ash-free basis and what each option could come from.
m, M, A, VM = 50.0, 0.80, 7.85, 15.90
FC = m - M - A - VM
print(f"FC = {FC:.2f} g; daf base = {m-M-A:.2f} g; FC daf = {100*FC/(m-M-A):.2f} %")
print(f"as % of 100 g: FC = {100-M-A-VM:.2f} %, FC daf = {100*(100-M-A-VM)/(100-M-A):.2f} %")
print(f"FC as received {100*FC/m:.2f} %, dry {100*FC/(m-M):.2f} %, coke residue (FC+ash) {100*(FC+A)/m:.2f} %")
