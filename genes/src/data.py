"""Every FDA-approved therapy that supplies a working copy of a gene behind an inherited disease (FDA list current as of Dec. 22, 2026)."""
from datetime import date
AA = dict(RPE65=533, SMN1=294, HBB=147, ABCD1=745, F9=461, COL7A1=2944, DMD=3685, F8=2351, ARSA=507, DDC=480, WAS=502, ITGB2=769, OTOF=1997, G6PC1=357, SGSH=502)
CDS = {g: 3 * (n + 1) for g, n in AA.items()}                       # letters in the coding sequence, with the stop signal
SENT = dict(CDS); SENT['F8'] = 3 * (2351 - 908 + 14 + 1); SENT['DMD'] = round(138 / 426.778 * 3685) * 3 + 3   # shortened versions
T = [("Luxturna","RPE65","Inherited blindness","AAV",date(2017,12,18)),("Zolgensma","SMN1","Spinal muscular atrophy","AAV",date(2019,5,24)),
 ("Zynteglo","HBB","Beta thalassemia","lentivirus",date(2022,8,17)),("Skysona","ABCD1","Adrenoleukodystrophy","lentivirus",date(2022,9,16)),("Hemgenix","F9","Hemophilia B","AAV",date(2022,11,22)),
 ("Vyjuvek","COL7A1","Blistering skin disease","herpes virus",date(2023,5,19)),("Elevidys","DMD","Duchenne muscular dystrophy","AAV",date(2023,6,22)),("Roctavian","F8","Hemophilia A","AAV",date(2023,6,29)),("Lyfgenia","HBB","Sickle cell disease","lentivirus",date(2023,12,8)),
 ("Lenmeldy","ARSA","Metachromatic leukodystrophy","lentivirus",date(2024,3,18)),("Beqvez","F9","Hemophilia B","AAV",date(2024,4,25)),("Kebilidi","DDC","AADC deficiency","AAV",date(2024,11,13)),
 ("Zevaskyn","COL7A1","Blistering skin disease","retrovirus",date(2025,4,28)),("Itvisma","SMN1","Spinal muscular atrophy","AAV",date(2025,11,24)),("Waskyra","WAS","Wiskott-Aldrich syndrome","lentivirus",date(2025,12,9)),
 ("Kresladi","ITGB2","LAD-I immune deficiency","lentivirus",date(2026,3,27)),("Otarmeni","OTOF","Inherited deafness","two AAVs",date(2026,4,23)),("Genglycos","G6PC1","Glycogen storage disease","AAV",date(2026,8,19)),("Fayuvi","SGSH","Sanfilippo syndrome","AAV",date(2026,9,17))]
ROW, R, RB, RR = 1.145, .30, .072, .033                                # row height and strand sizes, in thousands of letters
