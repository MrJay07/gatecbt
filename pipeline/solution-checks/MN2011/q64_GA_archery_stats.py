# GATE 2011 GA Q64 - accuracy (mean) and consistency (spread) of four archers
import statistics as st
data = {"P": [1, 5, 1, 10, 1, 10, 5], "Q": [5, 10, 1, 10, 5, 5, 10],
        "R": [1, 10, 1, 1, 5, 1, 1], "S": [10, 1, 5, 1, 10, 1, 1]}
for k, v in data.items():
    m = st.mean(v); sd = st.pstdev(v); ssd = st.stdev(v)
    mad = sum(abs(x - m) for x in v) / len(v)
    print(f"{k}: total {sum(v)}, mean {m:.4f}, var {st.pvariance(v):.4f}, SD {sd:.4f}, sample SD {ssd:.4f}, CV {sd/m:.4f}, MAD {mad:.4f}, range {max(v)-min(v)}")
