import re
from decimal import Decimal as D
print(f"{sum(map(D,re.findall(r'took=\s*([-+]?[\d.]+)\s*ms',open(0).read().replace(',',''))),D(0)).normalize():f}")
