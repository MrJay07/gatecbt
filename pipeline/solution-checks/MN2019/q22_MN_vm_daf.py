# GATE 2019 MN Q22: proximate analysis M = 2.46 %, VM = 25.73 %, ash = 42.89 % (air-dried basis)
M, VM, A = 2.46, 25.73, 42.89
FC = 100 - M - VM - A
daf_base = 100 - M - A
vm_daf = VM * 100 / daf_base
vm_db = VM * 100 / (100 - M)
print(f"fixed carbon (by difference) = {FC:.2f} %")
print(f"VM(daf) = {VM} x 100/(100 - {M} - {A}) = {VM}x100/{daf_base:.2f} = {vm_daf:.4f} -> {vm_daf:.2f} %")
print(f"FC(daf) = {FC*100/daf_base:.2f} %, check sum = {vm_daf + FC*100/daf_base:.2f}")
print(f"wrong: dry basis VM = {vm_db:.2f} %; ash-free only VM = {VM*100/(100-A):.2f} %")
