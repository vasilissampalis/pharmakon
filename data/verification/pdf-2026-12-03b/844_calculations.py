# Reader 844, round pdf-2026-12-03b: the editors' calculations printed on cards sc_wood_2006b, sc_betancourt_2011,
# sc_mccarron_1981 (and checks of printed statistics). Inputs are the printed values (pages named on the cards);
# the Wood monthly values are approximate readings of Figure 1 (p. 2 of 4) at 300 dpi. Run: python3 -I 844_calculations.py
import math
from statistics import mean
# --- Betancourt 2011: Model III coefficients in SD units (Table 4, SDs from Table 2), Wald p checks, attrition ---
# Betancourt Table 2 SDs (GCE, control) at A1-A3, and Model III (Table 4) GCE coefficient (SE)
sds={'Stroop':[18.0,17.7,11.9,11.8,9.7,10.1],'SWM':[15.4,17.3,15.0,14.1,19.6,16.8],
     'PPVT':[12.4,13.8,16.9,16.7,15.2,15.1],'Word':[7.6,6.6,5.4,5.8,11.3,9.1],'Face':[6.1,3.5,2.2,2.0,4.1,3.7]}
m3={'Stroop':(1.67,1.85),'SWM':(-3.60,2.66),'PPVT':(-2.89,2.58),'Word':(-0.24,1.14),'Face':(-1.02,0.53)}
for k,(b,se) in m3.items():
    sd=mean(sds[k]); lo,hi=b-1.96*se,b+1.96*se
    z=b/se; p=math.erfc(abs(z)/math.sqrt(2))
    print(f"{k}: b={b} CI {lo:.2f} to {hi:.2f}; meanSD {sd:.1f}; d {b/sd:.2f} ({lo/sd:.2f} to {hi/sd:.2f}); z {z:.2f} p {p:.3f}")
b,se=-2.69,1.24; print('word slope CI',round(b-1.96*se,2),round(b+1.96*se,2), 'p', round(math.erfc(abs(b/se)/math.sqrt(2)),3))
# p-value checks for Face 'Assessment no.' rows
for lab,b,se,pp in [('M1 face assess',0.18,0.30,0.054),('M2 face assess',0.18,0.30,0.051),('M3 face assess',0.42,0.30,0.025),('M3 PPVT env',5.91,2.86,0.039),('M3 PPVT female',-4.93,2.60,0.058),('M1 face GCE',-0.80,0.49,0.11)]:
    z=b/se; print(lab,'z',round(z,2),'p',round(math.erfc(abs(z)/math.sqrt(2)),3),'printed',pp)
# attrition
print('GCE lost excl deaths',105-1-55,(105-1-55)/105,(105-1-55)/104)
print('Ctl lost excl deaths',119-4-65,(119-4-65)/119,(119-4-65)/115)
print('retention',120/224)
# Env stim composite SDs
print('PPVT per 1 SD of composite', 5.91*0.78, 5.91*0.52, 5.91*0.65)
# Wood figure readings (approximate) drug trafficking
pre=[60,55,67,83,75,375,240,123,133,98,88,72]; post=[100,102,135,162,117,72,113,122,139,113,87,126]
print('pre mean',mean(pre),'post mean',mean(post))
import statistics
print('pre sd',statistics.stdev(pre),'post sd',statistics.stdev(post))
print('Oct-Feb pre',mean(pre[:5]),'post',mean(post[:5]))
ex=[i for i in range(12) if i not in (5,6)]
print('excluding Mar-Apr pre',mean([pre[i] for i in ex]),'post',mean([post[i] for i in ex]))
# Wood paired t check from printed SDs: implied SD of differences
for lab,md,t in [('traff',7.9,0.26),('assault',-6.2,-0.59),('vehicle',75.7,4.22)]:
    sdd=abs(md)*math.sqrt(12)/abs(t); print(lab,'implied SD diff',round(sdd,1))
# t-test p for df=11 via scipy if present
try:
    from scipy import stats
    for t in (0.26,0.59,4.22): print('t',t,'p',2*stats.t.sf(t,11))
except Exception as e: print('no scipy',e)
# McCarron: violence by PCP-only vs other drugs
v=354; vonly=round(0.60*v); print('violent PCP-only',vonly, vonly/597, (v-vonly)/403)
b=288; bonly=round(0.35*b); print('bizarre PCP-only',bonly,bonly/597,(b-bonly)/403)
a=340; aonly=round(0.60*a); print('agitated PCP-only',aonly,aonly/597,(a-aonly)/403)
h=185; honly=round(0.63*h); print('halluc PCP-only',honly,honly/597,(h-honly)/403)
print('altercation share of violent',130/354,(130+43+29)/354)
print('2/130',2/130,'2/1000',2/1000, '19/130',19/130,'43/130',43/130,'29/130',29/130)
print('hypogly tested',111/0.22,'cpk tested',356/0.70, 356/509, 254/0.5)
# Wilson CI for 354/1000
def wilson(k,n,z=1.96):
    p=k/n; d=1+z*z/n; c=p+z*z/(2*n); s=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n)); return (c-s)/d,(c+s)/d
print('violent CI',wilson(354,1000))
print('urine positive of 594', 0.83*594)

# --- Wood 2006b: 95% intervals of the paired differences (t on 11 df), after minus before ---
try:
    from scipy import stats
    tc=stats.t.ppf(0.975,11)
    for lab,md,t,pre in [("trafficking",7.9,0.26,124),("assault/robbery",-6.2,-0.59,174),("vehicle",75.7,4.22,302)]:
        se=abs(md/t); lo,hi=md-tc*se,md+tc*se
        print(lab,"after-minus-before",round(-md,1),"CI",round(-hi,1),round(-lo,1),"as % of before mean",round(-hi/pre*100),round(-lo/pre*100))
except ImportError as e: print("scipy needed for the t quantile",e)
