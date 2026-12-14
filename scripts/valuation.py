from collect import *
fetch('valuation/nhb_dec2025.pdf','https://www.nhb.org.in/wp-content/uploads/2026/03/National-Press-Release-RESIDEX-Dec25-DV002.pdf','assessment price index proxy; not Cuddalore','National Housing Bank','Public release; reuse terms unverified')
import pymupdf
p=R/'raw/valuation/nhb_dec2025.pdf'
if p.exists():
 d=pymupdf.open(p);t='\n'.join(x.get_text() for x in d);(R/'metadata/nhb_dec2025.txt').write_text(t,encoding='utf-8');print(t[:4500])
