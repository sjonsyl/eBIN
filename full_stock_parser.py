#!/usr/bin/env python3
# Parse all items from the provided stock data

items_data = """
15L STEP-ON WASTE BINLab Consumables11X1N/AN/AUSABLE10000 1 GF-HIV-IHVN
1ml Syringe and needle (Dead deep)Harm reduction1001x1005B07730/06/2028USABLE670470000 67,047 40X100GF-HIV-IHVN
1ml Syringe and needle (Dead deep)Harm reduction11X15B07830/06/2028Below Specified Measure950000 95 GF-HIV-IHVN
2ml Syringe and needle (Dead deep)Harm reduction1001x1005B07430/06/2028USABLE324120000 32,412 40X100GF-HIV-IHVN
2ml Syringe and needle (Dead deep)Harm reduction11X15B07530/06/2028Below Specified Measure1520000 152 GF-HIV-IHVN
A4 PAPERLab Consumables5001X500N/AN/AUSABLE00000 -   NASCP
Absorbent Cotton Wool 500gLab Consumables11x123051031/05/2028USABLE22990000 2,299 30GF-HIV-IHVN
Alcohol Prepad Harm Reduction1001x1002024071831/07/2026USABLE99110000 9,911 100GF-HIV-IHVN
"""

print("Processing...")
lines = [l for l in items_data.strip().split('\n') if l.strip()]
print(f"Found {len(lines)} lines")
