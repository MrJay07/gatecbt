# GATE 2012 MN Q26: crude injury rate per 1000 from age-specific rates
rates = [1.8, 2.5, 4.5]      # per 1000
pop = [1000, 500, 300]
inj = [r * p / 1000 for r, p in zip(rates, pop)]
total = sum(pop)
crude = sum(inj) / total * 1000
print("injuries per group:", inj, " total injuries:", sum(inj), " population:", total)
print(f"injury rate per 1000 = {crude:.4f}")
print(f"simple mean of rates = {sum(rates)/3:.4f}; sum of rates = {sum(rates):.2f}")
print(f"injuries per person x 100 = {sum(inj)/total*100:.4f}")
