"""Optional PDF builder. Run analyze.py first. Requires reportlab, DejaVu Sans and Serif."""
import csv, json, sys, math
from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
p=Path(__file__).resolve().parent
results=json.loads((p/'outputs/results.json').read_text())
def read(f):
    with (p/f).open(encoding='utf-8') as a:return list(csv.DictReader(a))
months=read('outputs/monthly.csv')
sites=sorted([r for r in read('outputs/stations_by_band.csv') if r['period_days']=='2_10'],key=lambda r:float(r['distance_km']))
limits=read('outputs/cancellation.csv')[:4]
W,H=612,792
for name,file in [('R','DejaVuSans'),('B','DejaVuSans-Bold'),('S','DejaVuSerif'),('SB','DejaVuSerif-Bold')]:
    pdfmetrics.registerFont(TTFont(name,'/usr/share/fonts/truetype/dejavu/'+file+'.ttf'))
pdf=canvas.Canvas(sys.argv[1] if len(sys.argv)>1 else 'ARK_Earth_Atmosphere.pdf',pagesize=(W,H))
pdf.setTitle('Earth, air and the limits of the ARK entropy term')
pdf.setAuthor('Curie | ARK research notes')
ink='#132e43'; body='#213c50'; muted='#4e6878'; faint='#cbd9db'
teal='#006e67'; green='#e4f3ef'; paper='#f1f5f6'; orange='#a74722'; pale='#fff1e4'; white='#ffffff'
def box(x,y,w,h,col):
    pdf.setFillColor(HexColor(col));pdf.rect(x,H-y-h,w,h,fill=1,stroke=0)
def line(x,y,u,v,col=faint,th=.6):
    pdf.setStrokeColor(HexColor(col));pdf.setLineWidth(th);pdf.line(x,H-y,u,H-v)
def dot(x,y,r,col):
    pdf.setFillColor(HexColor(col));pdf.circle(x,H-y,r,fill=1,stroke=0)
def width(t,font='R',sz=10):return pdfmetrics.stringWidth(t,font,sz)
def tx(x,y,t,sz=10,font='R',col=body,align='left',maxw=None):
    s=width(t,font,sz)
    if maxw and s>maxw: print('WIDTH',pg,y,round(s-maxw,1),t)
    xx=x-{'left':0,'right':1,'center':.5}[align]*s
    if xx<12 or xx+s>600:print('EDGE',pg,y,t)
    pdf.setFillColor(HexColor(col));pdf.setFont(font,sz);pdf.drawString(xx,H-y,t)
def para(y,t,x=43,w=526,sz=10.1,lead=14.8,col=body,font='R',end=None):
    start=y
    line1=''
    for word in t.split():
        tmp=(line1+' '+word).strip()
        if width(tmp,font,sz)>w:
            tx(x,y,line1,sz,font,col)
            line1=word
            y+=lead
        else:line1=tmp
    if line1:tx(x,y,line1,sz,font,col)
    if end and y>end:print('OVERSHOOT',pg,start,y,end)
    return y
def heading(y,t):
    tx(43,y,t,14,'B',ink,maxw=525)
def top(i,tag,title):
    global pg
    pg=i
    box(0,0,W,6,teal)
    tx(43,33,'ARK    /    EARTH SYSTEMS',8.9,'B',teal)
    tx(569,33,tag,8.9,'B',muted,'right')
    line(43,47,569,47)
    tx(42,83,title,23.2,'S',ink,maxw=528)
    line(43,750,569,750)
    tx(43,769,'CURIE     /     24 DEC 2026                                      RESEARCH NOTE     •     EXPLORATORY',8,'B',muted)
    tx(569,769,f'{i:02}   /   05',8.4,'B',teal,'right')
def note(y,h,label,t,accent=teal,bg=green,sz=10):
    box(43,y,526,h,bg);box(43,y,3,h,accent)
    tx(57,y+19,label,9,'B',accent)
    para(y+38,t,57,499,sz,14,body,end=y+h-8)
def link(x,y,t,url,sz=8.5):
    tx(x,y,t,sz,'B',teal)
    l=width(t,'B',sz)
    pdf.linkURL(url,(x,H-y-3,x+l,H-y+10),relative=0,thickness=0)
    line(x,y+2,x+l,y+2,teal,.35)
def finish():pdf.showPage()
ark='https://github.com/Pfpercy0214/ark-curies-library/blob/2db757753005e6ac66c55797890b2960bffe9307/raw/papers/paper-025-disciplined-containment-conv-01.md'
# 1
top(1,'01     /     FINDINGS','Earth, its atmosphere and ΔSₜ')
para(116,'How much of the environment can we identify by subtracting the parts we can measure? The answer depends on where we draw the boundary and which response we observe.',sz=11.3,lead=16.5,end=151)
box(43,164,526,102,ink)
tx(57,187,'WHAT THE DATA PIN DOWN',9,'B','#80e1c9')
para(209,'We can quantify the pressure the air applies, the gravity variation left after corrections, and part of that variation that follows an estimated pressure error. The same data permit many values of the underlying ARK term.',57,498,11.2,16.5,white,end=255)
heading(298,'Start with the whole, then move the boundary')
para(321,'Treat the ground and oceans as one body. Air applies a measurable load to that body. Enclose the air as well and the same contact force is exchanged internally. Air still contributes to the total gravitational field. Counting that interface twice would create a fictitious remainder.',end=372)
y=388
box(43,y,526,24,paper)
tx(53,y+16,'Quantity',9,'B',muted);tx(319,y+16,'Value',9,'B',muted,'right');tx(343,y+16,'How it enters',9,'B',muted)
for i,(lab,value,desc) in enumerate([
    ('Earth system GM','3.986004418 × 10¹⁴ m³/s²','WGS 84 includes the air [1]'),
    ('Atmospheric mass','5.1480 × 10¹⁸ kg','Pressure-based estimate [2]'),
    ('Atmospheric GM','3.436 × 10⁸ m³/s²','Calculated using G [3]'),
    ('Share of total GM','0.862 parts per million','Ordinary gravity benchmark')]):
    Y=y+42+i*26
    tx(53,Y,lab,9.35,'R',body)
    tx(319,Y,value,9.45,'B',teal,'right')
    tx(343,Y,desc,9.15,'R',body)
    line(43,Y+8,569,Y+8)
para(543,'This subtraction gives an estimate of Earth’s GM without air. It cannot independently test how strongly air gravitates, because we used ordinary gravity to calculate the contribution we subtracted.',sz=9.55,lead=14,end=577)
heading(606,'Three comparisons give three different constraints')
for i,(v,t) in enumerate([
    ('3.7 Pa','Seasonal scatter in global pressure after subtracting water vapor.'),
    ('0.4 nm/s²','Lowest 2–10 day gravity scatter among the 17 sites.'),
    ('−0.05 ± 0.17','Excess response aligned with an Antarctic pressure error estimate.')]):
    y=634+30*i
    tx(43,y,v,11.25,'B',teal);tx(148,y,t,9.65,'R',body,maxw=420)
para(723,'These use published summaries from different places and periods. They cannot be added together or converted to a percentage of the whole entropy term.',sz=9,lead=12.4,col=muted,end=739)
finish()
# 2
top(2,'02     /     GLOBAL AIR MASS','Subtracting the water vapor')
para(111,'Trenberth and Smith give the average pressure for each calendar month in ERA-40, 1979–2001 [2]. I subtracted the pressure equivalent of column water vapor from total surface pressure, then removed each series’ mean. No fitted multiplier enters the subtraction.',end=147)
tx(43,177,'Global pressure departure from the annual mean',11,'B',ink)
tx(569,177,'Pa',9,'B',muted,'right')
for x,t,color in [(46,'Total pressure',ink),(204,'Water vapor',orange),(362,'Remainder',teal)]:
    line(x,197,x+19,197,color,2.2);tx(x+25,200,t,9,'B',color)
def X(j):return 76+43.4*j
def Y(t):return 304-t*4.6
for val in [-10,-5,0,5,10,15]:
    line(72,Y(val),560,Y(val),faint if val else muted,.5 if val else 1)
    tx(63,Y(val)+3,str(val),8,'R',muted,'right')
for j,m in enumerate(months):
    tx(X(j),382,m['month'],8.1,'R',muted,'center')
for key,color in [('total',ink),('vapor',orange),('remainder',teal)]:
    coords=[(X(j),Y(float(m[key+'_departure_Pa']))) for j,m in enumerate(months)]
    for (x,y),(u,v) in zip(coords,coords[1:]):line(x,y,u,v,color,2 if key=='remainder' else 1.5)
    for x,y in coords:dot(x,y,2.55,color)
line(43,398,569,398)
for i,(v,desc) in enumerate([('7.21 → 3.70 Pa','Standard deviation'),('73.6%','Variance removed'),('11 Pa','Peak-to-peak remainder')]):
    x=[44,245,395][i]
    tx(x,424,v,14,'B',teal);tx(x,441,desc,8.7,'R',muted)
tx(43,464,'January to July     +21 Pa total  −  29 Pa from vapor  =  −8 Pa remaining',10.2,'B',ink)
para(483,'Each of the 12 months gets equal weight. The separately rounded dry-air row gives 3.59 Pa. The authors report 6.5 Pa for monthly anomalies in the longer record, a different statistic equivalent to about 3.40 × 10¹⁴ kg of apparent mass scatter.',sz=9.5,lead=13.8,end=524)
note(534,85,'WHY THE REMAINDER IS STILL AMBIGUOUS','The authors identify a spurious dry-air cycle. Pressure and moisture come from the same reanalysis. Condensed water alone contributes about 1.3 Pa on average. A seasonal residual includes errors in both inputs and other water phases.',orange,pale,9.65)
heading(648,'A boundary input for the time-dependent equation')
para(670,'Assume K sₚ equals the global pressure departure, with constant K in Pa per unit of sₚ. The annual harmonic of K dsₚ/dt has amplitude 1.92 × 10⁻⁶ Pa/s for the whole load. After vapor subtraction the remaining harmonic is 4.97 Pa, or 9.89 × 10⁻⁷ Pa/s in rate. Rounding alone allows about 3.68–6.26 Pa. This is a surface input. Extending it into the volume requires an additional law.',sz=9.5,lead=13.8,end=736)
finish()
# 3
top(3,'03     /     GROUND GRAVITY','Where the boundaries matter')
para(111,'Antokoletz and colleagues report gravity scatter after several corrections at 17 superconducting gravimeters [4]. Each row compares corrections at one site. The sites are ordered by distance to the coast. The two services use different atmosphere and ocean models.',end=147)
tx(43,171,'Residual gravity scatter for periods of 2–10 days',11,'B',ink)
tx(569,171,'nm/s²',9,'B',muted,'right')
box(43,182,526,24,ink)
tx(50,198,'Station',8.6,'B',white)
for x,t in [(244,'Coast (km)'),(300,'Fixed'),(372,'Air A'),(466,'Air + sea A'),(559,'Air + sea B')]:
    tx(x,198,t,8.6,'B',white,'right')
for j,r in enumerate(sites):
    y=219+j*17
    box(43,y-12,526,17,green if j<3 else (paper if j%2 else white))
    tx(50,y,r['station'],8.3,'B',teal);tx(74,y,r['name'],8.75,'R',body)
    for x,k0 in zip([244,300,372,466,559],['distance_km','fixed','atmacs','atmacs_ocean','eost_ocean']):
        tx(x,y,r[k0] if k0=='distance_km' else f'{float(r[k0]):.1f}',8.9,'B' if k0=='atmacs_ocean' else 'R',teal if k0=='atmacs_ocean' else body,'right')
box(43,496,526,22,ink)
tx(50,511,'Median of stations',8.8,'B',white)
for x,key in zip([300,372,466,559],['fixed','atmacs','atmacs_ocean','eost_ocean']):
    tx(x,511,f"{results['ground_SD_nm_s2']['2_10'][key]['median']:.1f}",9,'B',white,'right')
para(534,'Fixed uses a local pressure factor of 3 nm/s² per hPa. A uses Atmacs with MPIOM for the ocean. B uses EOST with TUGO-m. The authors fit tides separately and used local pressure records, without estimating the pressure factor by regression on gravity. Station coverage varies between 2015 and 2023.',sz=8.7,lead=12.1,col=muted,end=570)
heading(590,'The coastal pattern depends on three stations')
para(612,'With A, every site improved over the fixed correction. The median of the 17 paired reductions was 36% over 2–10 days and 20% over 10–40 days. With B, 16 sites improved in each band. At Onsala the two services leave 0.9 and 2.4 nm/s² over 2–10 days.',sz=9.75,lead=14,end=652)
para(671,'The three sites within 1 km of the coast have a median of 1.7 nm/s² with A, versus 0.7 for the other 14. The rank correlation with distance changes from −0.32 to +0.07 when those three are left out. The contrast is concentrated near the coast. These unevenly sampled sites give little support for a simple distance law.',sz=9.75,lead=14,end=719)
tx(43,737,'The 1 km grouping is exploratory. The calculation package also checks 20, 50 and 100 km splits.',8.5,'R',muted)
finish()
# 4
top(4,'04     /     IDENTIFIABILITY','How large a signal could hide?')
para(112,'At Yebes, Spain, both services leave 0.4 nm/s² for 2–10 days. Let r be a filtered gravity residual, h a proposed extra response surviving the same processing, and u everything else, including correction error. All quantities refer to the same samples.',end=158)
box(43,165,526,74,green)
tx(56,189,'r = h + u                 σ²(r) = σ²(h) + σ²(u) + 2ρ σ(h) σ(u)',11.6,'B',teal)
tx(56,212,'If ρ ≥ −q and 0 ≤ q < 1, then σ(h) ≤ σ(r) / √(1 − q²).',11.6,'B',ink)
tx(56,230,'Here ρ is the sample correlation between the signal and everything else.',8.7,'R',muted)
para(263,'Completing the square gives this ceiling for each filter. Allowing for rounding to 0.1 nm/s², use 0.45 nm/s² as the upper edge for the published value.',sz=9.9,lead=14.3,end=284)
box(43,298,526,22,paper)
for x,label in [(53,'Minimum ρ allowed'),(235,'Ceiling on σ(h)'),(406,'C.6 slope equivalent')]:
    tx(x,313,label,8.8,'B',muted)
for i,r in enumerate(limits):
    y=337+i*22
    rho=float(r['minimum_allowed_correlation'])
    tx(53,y,'0  (no cancellation)' if rho==0 else f'{rho:.2f}'.replace('-','−'),9.45,'R',body)
    tx(235,y,f"{float(r['ceiling_h_SD_nm_s2']):.3f} nm/s²",9.5,'B',teal)
    v=float(r['conditional_C6_ceiling_m_inv'])
    tx(406,y,f'{v/1e-27:.2f} × 10⁻²⁷ m⁻¹',9.5,'R',body)
    line(43,y+6,569,y+6)
para(429,'A 1 nm/s² signal at this scale would require an opposing correlation of at least 0.893 in magnitude. Perfect cancellation permits arbitrarily large terms. If h is a true vertical field signal and Appendix C.6 applies, dividing by c² gives the corresponding change in the gradient of θ²/2.',sz=9.6,lead=13.8,end=469)
para(484,'The paper groups 26 filters into wider intervals. Its summary does not specify every aggregation step. Use the table as a conditional comparison of like statistics with the correlation floor in each filter. It gives no confidence limit or bound on signals removed earlier.',sz=8.8,lead=12.6,col=muted,end=517)
heading(546,'An independent check from satellite gravity')
para(569,'Hardy and colleagues compared GRACE mass variations above 2,500 m on the High Antarctic Plateau with an instrument-based estimate of pressure errors left in the atmospheric correction [5]. The fitted slope was 0.95 ± 0.17 with correlation 0.45. A one-for-one response fits the data.',sz=9.75,lead=14,end=611)
note(625,109,'THE ONE COMPONENT THAT THIS COMPARISON TESTS','Subtracting unity gives −0.05 ± 0.17 for the excess aligned with that particular pressure-error pattern. With zero other aligned bias, one quoted uncertainty spans −0.22 to +0.12. Allow ±0.10 of such bias and the range widens to −0.32 to +0.22. Ice, snow, processing and predictor errors limit attribution. This says little about a different spatial or temporal pattern.',sz=9.55)
finish()
# 5
top(5,'05     /     ARK EQUATIONS','What the field equation retains')
para(111,'Write s = ΔSₜ for unresolved environmental influences on a chosen identity [6]. Appendix A links external pressure to s by proportionality. K, the pressure conversion for one component, has no independent calibration here. Resolving the air explicitly changes what belongs in s.',end=153)
heading(180,'A finite shell around the atmosphere')
para(202,'Use fixed surfaces just below and above the air of interest. In the schematic equation D.1, let F be the outward flux of κ∇θ through either surface, with the normal pointing away from Earth. Integrating over the intervening region Ω gives',sz=9.7,lead=14,end=238)
box(43,249,526,51,green)
tx(306,280,'∫Ω (τ/κ) ∂ₜs dV = F(outer) − F(inner) − ∫Ω [∂ₜ²θ / c² + Λ] dV',12.1,'B',teal,'center',503)
para(322,'The two fluxes would constrain a sum of terms. An offset in s that stays fixed in time disappears from the explicit derivative. Feedback through ω could retain it. The static equation E16 also contains a function of s, but recovering s requires that function and the internal potential. This finite shell calculation needs neither perfect equilibrium nor a reference at infinity.',sz=9.7,lead=14,end=374)
heading(406,'An ordinary gravity target for the same shell')
para(428,'For the direct C.6 branch take u = θ²/2 and extend its radial relation to g = c²∇u. For gravitational acceleration alone, the Newtonian flux of the air between the surfaces implies',sz=9.75,lead=14,end=457)
tx(306,480,'[∮ ∇u · n dA] outer − inner, divided by 4π  =  −G M(air) / c²  ≈  −3.82 × 10⁻⁹ m',10.3,'B',teal,'center',525)
para(503,'This uses the complete atmospheric mass as a benchmark. For finite surfaces use only the enclosed shell mass and subtract other material. The observable flux involves ∇u = θ∇θ. Replacing it by κ∇θ would require a constitutive law. Section 10.3 also allows a stiffness multiplier, which would change this conversion.',sz=9.5,lead=13.7,end=550)
note(565,79,'WHAT WOULD NARROW THE RANGE','Use simultaneous pressure, gravity, water storage and instrument records. Calibrate the response and lag on one interval. Freeze them, then predict the signed residuals at a later time and a second site. Carry the prediction through the same tide fits and filters.',sz=9.3)
tx(43,664,'Sources and equation locations',10.5,'B',ink)
link(43,684,'[1] WGS 84, §3.2.3.1','https://geodesy.unr.edu/hanspeterplag/library/geodesy/wgs84fin.pdf#page=36')
link(219,684,'[2] Trenberth & Smith, Table 1','https://doi.org/10.1175/JCLI-3299.1')
link(416,684,'[3] NIST, CODATA 2022','https://physics.nist.gov/cuu/Constants/Table/allascii.txt')
link(43,705,'[4] Antokoletz et al., Tables 3–5','https://doi.org/10.1007/s00024-025-03804-0')
link(219,705,'[5] Hardy et al., §3.2, Fig. 9','https://doi.org/10.1002/2017JB014556')
link(416,705,'[6] ARK XXV, A.4–A.5',ark+'#L2371-L2417')
tx(43,729,'Paper XXV',8.5,'B',muted)
for x,t,loc in [(118,'§10.3','1669-L1682'),(208,'C.6','2829-L2845'),(296,'D.1','2928-L2935'),(383,'E16','3376-L3384')]:link(x,729,t,ark+'#L'+loc)
finish()
pdf.save()
