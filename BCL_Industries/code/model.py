"""BCL Industries model: history, driver-based forecast, valuation, technicals.
All Rs crore unless stated. Writes work/model.json."""
import json, csv, math, statistics as st
from datetime import datetime

OUT = {}
PRICE = 26.84            # NSE close 18 Dec 2026
SHARES = 29.5163         # crore shares (FV Re 1)
MCAP = PRICE * SHARES

# ---------------- History (company consolidated, as reported) ----------------
# FY22-FY23 from investor decks (5-yr charts) + Screener; FY24-FY26 from Q4FY26 deck tables.
hist = {
 'FY22': dict(rev_total=2001, ebitda=146, pat=85, equity=378),
 'FY23': dict(rev_total=1827, ebitda=130, pat=64, equity=490),
 'FY24': dict(rev_ops=2201, oi=8, rev_total=2209, ebitda=199, dep=36, fin=33, pbt=130, tax=34, pat=96,
              equity=673.5, borrow=476.0, cash=5.7, cfo=39, capex=137, eps=3.43),
 'FY25': dict(rev_ops=2910, oi=9, rev_total=2919, ebitda=214, dep=46, fin=31, pbt=137, tax=34, pat=103,
              equity=831.4, borrow=535.2, cash=27.7, cfo=63, capex=134, eps=3.26),
 'FY26': dict(rev_ops=2904, oi=9, rev_total=2913, ebitda=251, dep=51, fin=33, pbt=167, tax=41, pat=125.4,
              equity=951.1, borrow=568.1, cash=157.5, cur_inv=40.1, cfo=325, capex=132, eps=3.90),
}
# Screener (net of excise) attributable PAT, for per-share history
scr_pat = {'FY17':9.76,'FY18':17.98,'FY19':41.35,'FY20':25.92,'FY21':41.81,'FY22':84.84,'FY23':66.29,'FY24':90.3,'FY25':94.97,'FY26':114.98}
scr_shares = {'FY17':14.15,'FY18':15.71,'FY19':17.43,'FY20':19.15,'FY21':24.15,'FY22':24.15,'FY23':24.15,'FY24':27.24,'FY25':29.52,'FY26':29.52}
scr_price = {'FY17':6.11,'FY18':13.95,'FY19':9.92,'FY20':3.28,'FY21':10.71,'FY22':44.51,'FY23':39.37,'FY24':56.2,'FY25':35.74,'FY26':26.06}
# Screener share counts are pre-split (FV 10) until FY23; split 10:1 Oct 2023 -> adjust to FV1 crore shares
adj_sh = dict(scr_shares)  # Screener 'Adjusted Equity Shares in Cr' already split-adjusted
pe_hist = {}
for k in scr_pat:
    eps = scr_pat[k]/adj_sh[k]
    pe_hist[k] = round(scr_price[k]/eps,1)
OUT['pe_hist'] = pe_hist
OUT['pe_median_5y'] = st.median([pe_hist[k] for k in ['FY22','FY23','FY24','FY25','FY26']])
OUT['pe_median_10y'] = st.median(list(pe_hist.values()))

# Distillery operating history
dist_hist = {
 'FY22': dict(ena=30229, eth=41697, ebitda=81),
 'FY23': dict(ena=36876, eth=67914, ebitda=96),
 'FY24': dict(ena=40787, eth=131876, ebitda=178, rev=1370),
 'FY25': dict(ena=33219, eth=196099, ebitda=192, rev=1929, rev_eth=1392, rev_ena=218, ena_kl_deck=30086),
 'FY26': dict(ena=59458, eth=191323, ebitda=223, rev=2020, rev_eth=1276, rev_ena=352, ena_kl_deck=52832),
 'H1FY27': dict(ena=41890, eth=77288, ebitda=117, rev=970, rev_eth=506, rev_ena=243),
}
for k,v in dist_hist.items():
    v['vol'] = v['ena']+v['eth']
    v['ebitda_per_l'] = round(v['ebitda']*1e7/(v['vol']*1000),2)
    if 'rev' in v: v['rev_per_l'] = round(v['rev']*1e7/(v['vol']*1000),2)
    if 'rev_eth' in v: v['eth_real'] = round(v['rev_eth']*1e7/(v['eth']*1000),2)
    if 'rev_ena' in v: v['ena_real'] = round(v['rev_ena']*1e7/((v.get('ena_kl_deck') or v['ena'])*1000),2)
OUT['dist_hist'] = dist_hist

# Quarterly (company consolidated)
quarters = ['Q1FY26','Q2FY26','Q3FY26','Q4FY26','Q1FY27','Q2FY27']
q = dict(
  rev=[821,719,756,608,623,695],   # rev from ops; Q1FY26 = H1FY26 1540 - Q2 719
  ebitda=[56,69,68,58,66,66],
  pat=[33,32,35,26,36,29],
  eth_kl=[55461,51750,47420,34490,37787,39501],
  ena_kl=[7960,12129,15330,17413,19376,22514],
)
OUT['quarters']=dict(labels=quarters, **q)

# ---------------- Forecast assumptions (base) ----------------
A = {
 'base': dict(
   cap_klpd=[900, 900, 1150],           # FY27E, FY28E, FY29E nameplate (Goyal 250 from H2FY29)
   op_days=[None, 330, 330],
   util=[None, 0.88, 0.88],
   goyal_kl_29=21000,                    # ~120 days x 250 KLPD x 70%
   ebitda_per_l=[7.5, 8.25, 8.75],       # H2FY27 / FY28 / FY29
   rev_per_l=[80.0, 81.0, 82.0],
   ref_rev=[700, 750, 800], ref_margin=[0.040, 0.040, 0.040],
   other_rev=[25, 25, 25], other_ebitda=[2, 3, 3],
   dep=[59, 61, 69], fin=[30, 27, 30], tax=0.252,
   h2_days=182, h2_util=0.85,
   capex=[60, 160, 150],                 # incl. Goyal ~Rs250cr over FY28-29 + CBG start + maintenance
   wc_days_change=[0,0,0],
 ),
}
A['bear'] = dict(A['base'], ebitda_per_l=[6.5, 6.5, 7.0], util=[None,0.82,0.82], h2_util=0.80, ref_margin=[0.03,0.03,0.03])
A['bull'] = dict(A['base'], ebitda_per_l=[8.5, 10.0, 10.5], util=[None,0.93,0.93], h2_util=0.92, ref_margin=[0.045,0.045,0.045])

H1 = dict(rev=1319, oi=9, ebitda=132, dep=29, fin=15, pbt=88, tax=23, pat=65, pat_attr=61.4, dist_vol=119178,
          dist_rev=970, dist_ebitda=117, ref_rev=337, ref_ebitda=15)

def forecast(a):
    yrs=['FY27E','FY28E','FY29E']; f={}
    for i,y in enumerate(yrs):
        if i==0:
            h2vol = 900*a['h2_days']*a['h2_util']
            vol = H1['dist_vol'] + h2vol
            d_ebitda = H1['dist_ebitda'] + h2vol*1000*a['ebitda_per_l'][0]/1e7
            d_rev = H1['dist_rev'] + h2vol*1000*a['rev_per_l'][0]/1e7
        else:
            vol = 900*a['op_days'][i]*a['util'][i] + (a['goyal_kl_29'] if y=='FY29E' else 0)
            d_ebitda = vol*1000*a['ebitda_per_l'][i]/1e7
            d_rev = vol*1000*a['rev_per_l'][i]/1e7
        r_rev=a['ref_rev'][i]; r_e=r_rev*a['ref_margin'][i]
        if i==0:  # H1 actual + H2
            r_e = H1['ref_ebitda'] + (r_rev-H1['ref_rev'])*a['ref_margin'][0]
        rev = d_rev + r_rev + a['other_rev'][i]
        ebitda = d_ebitda + r_e + a['other_ebitda'][i]
        pbt = ebitda - a['dep'][i] - a['fin'][i]
        tax = pbt*a['tax']; pat = pbt-tax
        nci = 3.6 if i==0 else 0     # Q1FY27 NCI (65.0 total - 61.4 attributable in H1)
        pat_attr = pat - nci
        f[y]=dict(dist_vol=round(vol), dist_rev=d_rev, dist_ebitda=d_ebitda, ref_rev=r_rev, ref_ebitda=r_e,
                  rev=rev, ebitda=ebitda, margin=ebitda/rev, dep=a['dep'][i], fin=a['fin'][i], pbt=pbt, tax=tax,
                  pat=pat, pat_attr=pat_attr, eps=pat_attr/SHARES, capex=a['capex'][i])
    return f

F = {k:forecast(v) for k,v in A.items()}
OUT['assump']=A; OUT['forecast']=F

# ---------------- Balance sheet roll / net debt ----------------
# Sep-26: borrowings 231.9+270.7 = 502.6 ; cash 35.9 ; current investments (MF) 61.6
nd_sep26 = 502.6 - 35.9 - 61.6
OUT['net_debt_sep26'] = round(nd_sep26,1)
def nd_path(f):
    nd = {}
    prev = 568.1-157.5-40.1   # Mar-26 net debt incl. MF = 370.5
    for y,v in f.items():
        cfo = v['ebitda'] - v['tax'] - v['fin']*0  # interest in financing
        wc = -40 if y=='FY27E' else -10          # modest WC build with volume
        fcf = v['ebitda'] - v['tax'] + wc - v['capex'] - v['fin'] - 9  # dividends ~Rs9cr
        if y=='FY27E': fcf -= 55   # Svaksha 25% buyout cash (~Rs55cr, Jun-26)
        prev = prev - fcf
        nd[y]=round(prev,1)
    return nd
OUT['net_debt']= {k:nd_path(v) for k,v in F.items()}

# ---------------- Valuation ----------------
def sotp(f, nd, mult_d, mult_r, y='FY28E'):
    v=f[y]
    d = v['dist_ebitda']*mult_d; r = v['ref_ebitda']*mult_r
    land = 40*0.75   # oil-mill land ~Rs30cr (mgmt) + plots ~Rs10cr, 25% haircut
    invest = 41.2    # non-current investments (Sep-26)
    ev = d + r + land + invest
    netdebt = nd['FY27E']   # value at FY27E-end net debt (12m view)
    eq = ev - netdebt
    return dict(dist=d, ref=r, land=land, invest=invest, ev=ev, net_debt=netdebt, equity=eq, per_share=eq/SHARES)

S = {
 'bear': sotp(F['bear'], OUT['net_debt']['bear'], 5.0, 3.0),
 'base': sotp(F['base'], OUT['net_debt']['base'], 6.0, 4.0),
 'bull': sotp(F['bull'], OUT['net_debt']['bull'], 7.0, 4.5),
}
OUT['sotp']=S

# P/E cross-check
pe_x = {'bear':7.0,'base':9.0,'bull':11.0}
OUT['pe_val'] = {k: dict(eps=F[k]['FY28E']['eps'], pe=pe_x[k], value=F[k]['FY28E']['eps']*pe_x[k]) for k in F}

# DCF (FCFF) base
def dcf(f, wacc=0.125, g=0.04, ebitda_growth_after=0.05):
    rows=[];
    tax=0.252
    # explicit FY27E (H2 only counted 0.5), FY28E, FY29E, then FY30-FY33 fade
    seq=[]
    for y in ['FY28E','FY29E']:
        v=f[y]; ebit=v['ebitda']-v['dep']
        fcff = ebit*(1-tax) + v['dep'] - v['capex'] - 10
        seq.append((y, v['ebitda'], ebit, fcff))
    e=f['FY29E']['ebitda']; dep=f['FY29E']['dep']
    full_goyal_uplift = 250*330*0.75*1000*8.75/1e7 - 21000*1000*8.75/1e7   # full-year Goyal from FY30
    for i,y in enumerate(['FY30E','FY31E','FY32E','FY33E']):
        e = (e + (full_goyal_uplift if i==0 else 0))*(1+ebitda_growth_after) if i>0 else e+full_goyal_uplift
        dep = dep+3
        capex = 70 + 5*i
        ebit=e-dep
        fcff = ebit*(1-tax)+dep-capex-10
        seq.append((y,e,ebit,fcff))
    pv=0; out=[]
    for t,(y,e,ebit,fcff) in enumerate(seq, start=1):
        # FY28E cash flows ~1.3 yrs away from Dec-26; approximate t-0.7
        df = (1+wacc)**(t-0.7+0.5-0.5)
        df = (1+wacc)**(t+0.3-1)   # mid-year-ish: FY28 mid ~ 0.8y
        df = (1+wacc)**(0.8+(t-1))
        pv += fcff/df; out.append(dict(year=y, ebitda=round(e,1), ebit=round(ebit,1), fcff=round(fcff,1), df=round(df,3), pv=round(fcff/df,1)))
    tv = seq[-1][3]*(1+g)/(wacc-g); pvtv = tv/((1+wacc)**(0.8+len(seq)-1))
    ev = pv+pvtv + 41.2 + 30   # + investments + land
    eq = ev - OUT['net_debt_sep26']
    return dict(rows=out, pv_explicit=round(pv,1), tv=round(tv,1), pv_tv=round(pvtv,1), ev=round(ev,1), equity=round(eq,1), per_share=round(eq/SHARES,2), wacc=wacc, g=g)

OUT['dcf']=dcf(F['base'])
# DCF sensitivity
OUT['dcf_sens'] = {f'{w:.3f}':{f'{g:.3f}':dcf(F['base'],w,g)['per_share'] for g in [0.03,0.035,0.04,0.045,0.05]} for w in [0.115,0.12,0.125,0.13,0.135]}

# WACC build
ke = 0.067 + 1.1*0.07 + 0.01   # rf 6.7% (10y G-sec ~), beta 1.1, ERP 7%, small-cap premium 1%
kd = 0.07*(1-0.252)
mv_e = MCAP; mv_d = 502.6
wacc = (ke*mv_e + kd*mv_d)/(mv_e+mv_d)
OUT['wacc_build']=dict(rf=0.067,beta=1.1,erp=0.07,scp=0.01,ke=ke,kd_pre=0.07,kd=kd,we=mv_e/(mv_e+mv_d),wd=mv_d/(mv_e+mv_d),wacc=wacc)

# Reverse DCF: what flat-perpetuity EBITDA per litre does the price imply? Steady-state FCFF at FY28 run-rate
def implied():
    ev_now = MCAP + OUT['net_debt_sep26'] - 41.2 - 30
    # steady FCFF = (EBITDA - dep)*(1-t) + dep - maint capex(60) ; growth g=4% wacc 12.5%
    w,g=0.125,0.04
    need_fcff = ev_now*(w-g)
    # EBITDA s.t. (E-65)*(0.748)+65-60 = need
    E = (need_fcff - 5)/0.748 + 65
    other = 30+3
    dist = E-other
    vol = 900*330*0.88
    return dict(ev_now=round(ev_now,1), need_fcff=round(need_fcff,1), implied_ebitda=round(E,1), implied_dist_ebitda=round(dist,1), implied_per_l=round(dist*1e7/(vol*1000),2))
OUT['reverse_dcf']=implied()

# Sensitivity: FY28E EPS to EBITDA/L and utilization
def eps_for(epl, util):
    a=dict(A['base']); a['ebitda_per_l']=[7.5,epl,8.75]; a['util']=[None,util,0.88]
    return forecast(a)['FY28E']['eps']
OUT['eps_sens']={f'{epl}':{f'{u}':round(eps_for(epl,u),2) for u in [0.78,0.83,0.88,0.93]} for epl in [6.0,7.0,8.25,9.0,10.0]}
OUT['tp_sens']={k:{u:round(val*9.0,1) for u,val in d.items()} for k,d in OUT['eps_sens'].items()}

# Scenario probabilities / target
tp={k: 0.6*S[k]['per_share']+0.4*OUT['pe_val'][k]['value'] for k in S}
OUT['targets']=tp
OUT['prob_weighted']=0.25*tp['bear']+0.5*tp['base']+0.25*tp['bull']
print('TARGETS', tp, 'PW', OUT['prob_weighted'])
OUT['blend']=dict(sotp=S['base']['per_share'], pe=OUT['pe_val']['base']['value'], dcf=OUT['dcf']['per_share'])

# ---------------- Unit economics per litre (ESY 2026-27) ----------------
ue = {}
def econ(name, price, grain_rs_kg, l_per_kg, ddgs_credit, conv):
    rm = grain_rs_kg/l_per_kg
    margin = price - rm + ddgs_credit - conv
    ue[name]=dict(price=price, rm=round(rm,1), ddgs=ddgs_credit, conv=conv, margin=round(margin,1))
econ('Maize @ Rs24/kg', 68.86, 24.0, 0.37, 8.0, 6.0)
econ('Maize @ Rs29/kg', 68.86, 29.0, 0.37, 8.5, 6.0)
econ('FCI rice @ Rs23.9/kg', 60.32, 23.9, 0.45, 5.0, 6.0)
econ('Broken rice (DFG) @ Rs20/kg', 64.0, 20.0, 0.43, 5.0, 6.0)
OUT['unit_econ']=ue

# ---------------- Technicals ----------------
rows=[]
with open('/mnt/user-data/uploads/5d5ab91e-19-12-2021-TO-19-12-2026-BCLIND-EQ-N.csv', encoding='utf-8-sig') as fh:
    rd=csv.reader(fh); hdr=next(rd)
    for r in rd:
        d=datetime.strptime(r[2].strip(),'%d-%b-%Y')
        num=lambda s: float(s.replace(',',''))
        rows.append(dict(date=d, open=num(r[4]), high=num(r[5]), low=num(r[6]), close=num(r[8]), vol=num(r[10]), dly=float(r[14]) if r[14].strip() not in ('','-') else None))
rows.sort(key=lambda x:x['date'])
split=datetime(2023,10,27)
for r in rows:
    if r['date']<split:
        for k in ('open','high','low','close'): r[k]/=10
        r['vol']*=10
closes=[r['close'] for r in rows]
def sma(n,i): return sum(closes[i-n+1:i+1])/n if i>=n-1 else None
def ema_series(n):
    k=2/(n+1); e=[];
    for i,c in enumerate(closes): e.append(c if i==0 else c*k+e[-1]*(1-k))
    return e
last=len(rows)-1
rsi_n=14; gains=[];losses=[]
for i in range(1,len(closes)):
    ch=closes[i]-closes[i-1]; gains.append(max(ch,0)); losses.append(max(-ch,0))
ag=sum(gains[:rsi_n])/rsi_n; al=sum(losses[:rsi_n])/rsi_n
for i in range(rsi_n,len(gains)):
    ag=(ag*(rsi_n-1)+gains[i])/rsi_n; al=(al*(rsi_n-1)+losses[i])/rsi_n
rsi=100-100/(1+ag/al) if al else 100
e12=ema_series(12); e26=ema_series(26); macd=[a-b for a,b in zip(e12,e26)]
k=2/10; sig=[]
for i,m in enumerate(macd): sig.append(m if i==0 else m*k+sig[-1]*(1-k))
yr=[r for r in rows if r['date']>=datetime(2025,12,19)]
# ATR14
trs=[]
for i in range(1,len(rows)):
    h,l,pc=rows[i]['high'],rows[i]['low'],rows[i-1]['close']; trs.append(max(h-l,abs(h-pc),abs(l-pc)))
atr=sum(trs[-14:])/14
# returns
def ret(days):
    d0=rows[last]['date']; tgt=[r for r in rows if (d0-r['date']).days>=days]
    return closes[last]/tgt[-1]['close']-1 if tgt else None
vol20=sum(r['vol'] for r in rows[-20:])/20; vol100=sum(r['vol'] for r in rows[-100:])/100
import math
lr=[math.log(closes[i]/closes[i-1]) for i in range(len(closes)-250,len(closes))]
ann_vol=st.pstdev(lr)*math.sqrt(250)
OUT['tech']=dict(
  last=closes[last], date=rows[last]['date'].strftime('%d %b %Y'),
  sma20=round(sma(20,last),2), sma50=round(sma(50,last),2), sma100=round(sma(100,last),2), sma200=round(sma(200,last),2),
  rsi14=round(rsi,1), macd=round(macd[-1],3), macd_signal=round(sig[-1],3), atr14=round(atr,2),
  hi52=max(r['high'] for r in yr), lo52=min(r['low'] for r in yr),
  hi52_date=max(yr,key=lambda r:r['high'])['date'].strftime('%d %b %Y'), lo52_date=min(yr,key=lambda r:r['low'])['date'].strftime('%d %b %Y'),
  r1m=ret(30), r3m=ret(91), r6m=ret(182), r1y=ret(365), r3y=ret(1095),
  vol20=round(vol20), vol100=round(vol100), ann_vol=round(ann_vol,3),
  ath=max(r['high'] for r in rows), ath_date=max(rows,key=lambda r:r['high'])['date'].strftime('%d %b %Y'),
  dly20=round(st.mean([r['dly'] for r in rows[-20:] if r['dly']]),1),
)
# series for charts (weekly closes + SMA50/200)
ser=[]
for i,r in enumerate(rows):
    ser.append(dict(d=r['date'].strftime('%Y-%m-%d'), c=round(r['close'],2), s50=round(sma(50,i),2) if sma(50,i) else None, s200=round(sma(200,i),2) if sma(200,i) else None, v=r['vol']))
OUT['price_series']=ser
OUT['market']=dict(price=PRICE, shares=SHARES, mcap=round(MCAP,1), ev=round(MCAP+nd_sep26,1))

json.dump(OUT, open('/home/claude/bcl/work/model.json','w'), indent=1, default=str)

# --------- print summary ---------
print('P/E history', pe_hist, 'median5y', OUT['pe_median_5y'])
for k,v in dist_hist.items(): print(k, v)
for sc in ['bear','base','bull']:
    print('==',sc)
    for y,v in F[sc].items(): print(y, {kk:round(vv,2) for kk,vv in v.items()})
    print('ND', OUT['net_debt'][sc]); print('SOTP', {kk:round(vv,1) for kk,vv in S[sc].items()}); print('PE', OUT['pe_val'][sc])
print('DCF', OUT['dcf']['per_share'], OUT['dcf']['rows'], OUT['dcf']['pv_tv'])
print('WACC', OUT['wacc_build'])
print('REV DCF', OUT['reverse_dcf'])
print('EPS sens', OUT['eps_sens'])
print('UE', ue)
print('TECH', {k:v for k,v in OUT['tech'].items()})
print('market', OUT['market'], 'nd sep26', nd_sep26)
