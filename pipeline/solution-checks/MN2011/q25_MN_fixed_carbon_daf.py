# GATE 2011 MN Q25: fixed carbon on dry, ash-free basis (50 g sample)
m, M, A, VM = 50.0, 0.80, 7.85, 15.90
FC = m - M - A - VM
daf = m - M - A
print(f"FC = {m} - {M} - {A} - {VM} = {FC:.2f} g")
print(f"FC (as received) = {100*FC/m:.2f} %, FC (dry) = {100*FC/(m-M):.2f} %")
print(f"FC (daf) = {FC:.2f}/{daf:.2f} = {100*FC/daf:.2f} %   <- correct from the printed data")
print(f"VM (daf) = {100*VM/daf:.2f} %")
# Parr dmmf check (no sulphur given): mineral matter ~ 1.08 A
print(f"FC (dmmf, Parr, S=0) = {100*FC/(m - M - 1.08*A):.2f} %")
# if VM loss included the moisture
VMc = VM - M; FCc = m - M - A - VMc
print(f"if VM includes moisture: FC = {FCc:.2f} g, FC(daf) = {100*FCc/daf:.2f} %")
# readings that give 83
print(f"daf fraction of the sample (m-M-A)/m = {100*daf/m:.2f} %")
FCp = 100 - M - A - VM
print(f"values read as % of 100 g: FC = {FCp:.2f} %, FC(daf) = {100*FCp/(100-M-A):.2f} %")
