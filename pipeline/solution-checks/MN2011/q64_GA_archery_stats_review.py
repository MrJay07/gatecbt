# Review check, GATE 2011 GA Q.64: accuracy and consistency measures for the four archers.
import statistics as st
data = {"P": [1, 5, 1, 10, 1, 10, 5], "Q": [5, 10, 1, 10, 5, 5, 10], "R": [1, 10, 1, 1, 5, 1, 1], "S": [10, 1, 5, 1, 10, 1, 1]}
for k, x in data.items():
    m = st.mean(x); sd = st.pstdev(x); med = st.median(x)
    mad_mean = sum(abs(v - m) for v in x) / len(x)
    mad_med = sum(abs(v - med) for v in x) / len(x)
    q = st.quantiles(x, n=4, method="inclusive"); qe = st.quantiles(x, n=4, method="exclusive")
    mode = st.mode(x); mc = x.count(mode)
    print(f"{k}: total {sum(x)}, mean {m:.3f}, SD {sd:.4f}, CV {sd/m:.3f}, MAD(mean) {mad_mean:.3f}, median {med}, MAD(median) {mad_med:.3f}, IQR incl {q[2]-q[0]:.2f} excl {qe[2]-qe[0]:.2f}, modal score {mode} x{mc}, bull's eyes {x.count(10)}")
