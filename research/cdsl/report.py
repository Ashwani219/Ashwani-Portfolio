"""Render the static December 2026 research edition. Requires reportlab."""
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import simpleSplit
from model import *

checks()
C=canvas.Canvas(str(ROOT/'CDSL-Research.pdf'),pagesize=(840,594),pageCompression=1,invariant=1)
C.setAuthor('Ashwani Kumar Singh')
C.setTitle('CDSL | The price of account growth')
ink='#10263B';navy='#10263B';teal='#00796F';mint='#56E4BE';gray='#52697B';paper='#F5F7F6';white='#FFFFFF';line='#DAE4E5';gold='#FFD17C';red='#AD4835';blue='#4175AD'
def box(x,y,w,h,col=white,r=0):
    C.setFillColor(HexColor(col));C.roundRect(x,594-y-h,w,h,r,fill=1,stroke=0)
def t(x,y,s,z=11,col=ink,b=0,a='left',maxw=None):
    font=['Helvetica','Helvetica-Bold','Times-Bold','Courier-Bold'][b]
    s=str(s)
    width=C.stringWidth(s,font,z)
    if width>(maxw or (840-x if a=='left' else x)):print('CHECK',page,s,width)
    C.setFont(font,z);C.setFillColor(HexColor(col))
    {'left':C.drawString,'right':C.drawRightString,'center':C.drawCentredString}[a](x,594-y,s)
def para(x,y,w,s,z=12,col=gray,dy=17):
    for row in simpleSplit(s,'Helvetica',z,w):
        t(x,y,row,z,col);y+=dy
    return y
def start(i,section,title,deck,src):
    global page
    page=i;C.bookmarkPage(str(i));C.addOutlineEntry(title,str(i))
    box(0,0,840,594,paper);box(0,0,840,5,teal)
    t(40,34,'AKS   /   EQUITY RESEARCH      +      NSE   CDSL',10,teal,3)
    t(800,34,'%02d    /    %s'%(i,section.upper()),10,gray,3,'right')
    t(40,84,title,32,ink,2,maxw=762)
    t(41,111,deck,12,gray,maxw=760)
    box(40,550,760,1,line);t(40,571,src,9,gray,maxw=650);t(800,571,'25 DEC 26    /    %02d'%i,9,teal,3,'right')
def end():C.showPage()
def note(y,head,copy):
    box(40,y,760,535-y,ink,9);t(57,y+24,head,13,mint,1)
    if para(57,y+45,721,copy,11.5,white,15)>551:print('note',page)
def card(x,y,w,h,title,s):
    box(x,y,w,h,white,8);t(x+16,y+24,title,13,teal,1,maxw=w-29)
    if para(x+16,y+47,w-32,s,11.5,gray,15)>y+h+4:print('card',page,title)
def grid(x,y,widths,rows,h=30,z=11):
    for j,row in enumerate(rows):
        box(x,y,sum(widths),h,ink if not j else (white if j%2 else '#E8EFEE'))
        dx=x
        for k,(s,w) in enumerate(zip(row,widths)):
            t(dx+w-10 if k and w<400 else dx+10,y+h/2+4,s,z,white if not j else (teal if not k else ink),int(not j or not k),'right' if k and w<400 else 'left',w-16)
            dx+=w
        y+=h
def bars(x,y,w,h,labs,vals,cols,fmt='{:.0f}',dark=False):
    step=w/len(labs);m=max(vals)
    for i,(lab,v) in enumerate(zip(labs,vals)):
        mid=x+(i+.5)*step;ht=h*v/m
        box(mid-step*.31,y+h-ht,.62*step,ht,cols[i],3)
        t(mid,y+h-ht-9,fmt.format(v),12,white if dark else ink,1,'center')
        t(mid,y+h+19,lab,10,'#C0D3DA' if dark else gray,0,'center')
def label(x,y,s):t(x,y,s,10,teal,3)
page=1;C.bookmarkPage('1');C.addOutlineEntry('Research brief','1')
box(0,0,840,594,ink);box(40,40,28,5,mint)
t(40,73,'ASHWANI KUMAR SINGH    /    EQUITY RESEARCH',11,mint,3)
t(800,73,'INDIA    +    MARKET INFRASTRUCTURE',10,white,3,'right')
t(40,169,'CDSL',84,white,2)
t(42,199,'Central Depository Services (India) Limited',15,white)
t(40,264,'The price of account growth',29,gold,2)
para(42,299,361,'CDSL added 2.83 crore accounts in a year. Yet more than half of the September quarter\'s year-on-year income growth came from IPOs and corporate actions. How much growth can investors count on?',14,white,21)
box(441,122,359,284,'#19394D',14)
t(462,154,'IPO & CORPORATE ACTION INCOME',11,mint,3)
t(462,177,'Quarterly  /  INR crore',11,white)
bars(454,223,332,132,[q['period'] for q in quarters],[q['events'] for q in quarters],['#5994A9']*4+[mint],dark=True)
for i,(v,l) in enumerate([('19.34 cr','Demat accounts'),('INR 504 cr','Trailing net profit'),('56.6x','Trailing P/E'),('INR 1,368','24 Dec reference price')]):
    x=42+193*i;box(x,444,171,1,'#456576');t(x,481,v,22,mint,1);t(x,503,l,11,white)
t(42,558,'25 DECEMBER 2026     /     CONSOLIDATED     /     RESEARCH CASE STUDY     /     UNRATED',10,white,3)
end()
start(2,'Earnings review','Where the extra INR 76 crore came from','September 2026 quarter versus September 2025  /  Consolidated total income rose from INR 341 crore to INR 417 crore.','Sources  01, 02  |  INR crore. Contribution equals the line change divided by 76. Rounding may affect totals.')
label(40,151,'CONTRIBUTION TO YEAR-ON-YEAR INCOME GROWTH')
for i,(name,k) in enumerate(zip(['IPO & corporate actions','Issuer fees','Debit transactions','Online data','Other income','Investment income'],['events','issuer','debit','data','other','treasury'])):
    delta=quarters[-1][k]-quarters[0][k];y=176+39*i
    t(40,y+13,name,11,ink,1);box(186,y,226,16,line,3)
    if delta:box(186,y,226*delta/40,16,teal if not i else blue,3)
    t(448,y+13,'%+d'%delta,11,ink,1,'right');t(508,y+13,'%.1f%%'%(delta/76*100),11,gray,0,'right')
card(535,140,265,126,'The recurring component','Annual issuer fees rose 12.2%. The previous year\'s eligible holdings influence fees, so new accounts can take time to affect billing.')
card(535,277,265,139,'The comparison that matters','Excluding IPOs and corporate actions, income rose from INR 279 crore to INR 315 crore, or 12.9%. That still includes treasury income and other fluctuating items.')
note(439,'Underwriting the rebound','Net profit rose 24% to INR 173 crore. If event income had stayed at INR 62 crore and costs were unchanged, a 25% marginal tax rate would put profit near INR 143 crore, just above last year\'s INR 140 crore. This isolates one driver and ignores variable costs.')
end()
start(3,'Business model','What CDSL gets paid for','Issuer fees account for 36% of trailing income. Trading activity is only one part of the business.','Sources  01, 04, 05  |  Twelve months to September 2026. Consolidated total income includes treasury income.')
label(40,151,'TRAILING MIX   /   INR 1,360 CRORE')
x=40
for k,col in zip(items,[teal,blue,ink,'#80C5B9','#DBA555','#9DABB9']):
    width=760*ttm[k]/1360;box(x,164,width-1,22,col);x+=width
grid(40,204,[166,80,80,434],[['Income line','INR cr','Mix','Economic driver']]+[[name,'%d'%ttm[k],'%.1f%%'%(ttm[k]/13.6),s] for k,name,s in zip(items,['Annual issuer','Transactions','IPO & actions','Online data','Investments','Other'],['Issuers pay for eligible positions, subject to minimum charges.','Participants pay for chargeable securities debits.','Allotments and corporate actions create processing work.','KYC registration and retrieval activity through CDSL Ventures.','Returns on company funds vary with markets and yields.','Residual services and other income need separate review.'])],31)
note(440,'Why turnover can mislead','The listed issuer schedule uses INR 11 per eligible position on the previous year\'s average, subject to minimums. The standard debit fee is INR 3.50 before discounts or exemptions. A cash-settled index option trade generates no delivery debit.')
end()
start(4,'Competitive position','Two very different measures of market share','CDSL leads in account count. NSDL holds the larger share of listed equity by value. Both comparisons use 31 March 2026.','Source  03  |  SEBI annual report, table 4.6. Listed equity excludes other assets held in custody. Shares use rounded inputs.')
for i,(name,a,b) in enumerate([('Investor accounts',1801,444),('Listed equity quantity',46357,101756),('Listed equity value',6393060,34778796)]):
    y=157+i*64;f=a/(a+b);t(40,y,name,12,ink,1);t(800,y,'CDSL %.1f%%     /     NSDL %.1f%%'%(100*f,100*(1-f)),11,gray,1,'right')
    box(40,y+11,760*f,19,teal);box(41+760*f,y+11,759-760*f,19,ink)
grid(40,347,[244,172,172,172],[['Measure','CDSL','NSDL','Combined'],['Accounts, lakh','1,801','444','2,245'],['Listed equity, INR lakh cr','63.93','347.79','411.72']],26)
note(438,'Account growth is a distribution advantage','CDSL captured 271 of 320 lakh net account additions in FY26, about 85%. SEBI recorded 1,218 lakh unique accounts across both systems. Multiple accounts and differences in portfolio size make account share a poor proxy for custody value or pricing power.')
end()
start(5,'Financial history','Sales doubled, but margins came under pressure','Five financial years to March 2026  /  Operating sales grew at 20.1% a year. Net profit grew at 9.9%.','Sources  06, 07  |  INR crore. Operating profit follows Screener classification. Margins use rounded sales and operating profit.')
for i,(key,name) in enumerate([('sales','SALES   /   INR CRORE'),('pat','NET PROFIT   /   INR CRORE')]):
    x=40+i*393;label(x,151,name)
    bars(x,190,365,101,[a['period'] for a in annual],[a[key] for a in annual],[blue]*4+[teal],'{:,.0f}')
grid(40,329,[200]+[112]*5,[['March year-end']+[a['period'] for a in annual],['Operating profit']+['%.0f'%a['operating_profit'] for a in annual],['Operating margin']+['%.1f%%'%(100*a['operating_profit']/a['sales']) for a in annual],['EPS, INR']+['%.2f'%a['eps'] for a in annual]],25)
note(442,'The FY26 margin squeeze','Sales rose INR 63 crore while operating expenses rose INR 106 crore. Operating profit fell INR 43 crore. The FY26 result shows how quickly higher costs can absorb fee growth. A recovery needs sustained cost discipline.')
end()
start(6,'Financial quality','Cash generation held up through the slowdown','Cash from operations covered 97% of cumulative profit over five years. Free cash flow covered 68%.','Source  07  |  Consolidated, INR crore. CFO is operating cash flow. FCF follows the data provider\'s free cash flow series.')
label(40,151,'CASH GENERATION   /   INR CRORE')
for i,r in enumerate(annual):
    y=180+48*i;t(40,y+14,r['period'],11,ink,1)
    for j,k in enumerate(['cfo','fcf']):
        w=r[k]*.58;box(92,y+j*15,w,11,[blue,teal][j],2);t(98+w,y+10+j*15,'%d'%r[k],10,gray)
t(92,423,'Operating cash flow',11,blue,1);t(235,423,'Free cash flow',11,teal,1)
card(482,138,318,143,'FY26 cash bridge','Net profit of INR 455 crore converted into INR 467 crore of operating cash. After INR 121 crore of implied investment in fixed assets, free cash flow was INR 346 crore. The FY23 outlier shows why one year can mislead.')
card(482,292,318,138,'Balance sheet at March 2026','Investments of INR 1,487 crore far exceeded INR 2 crore of borrowings. Some resources may support regulatory or operating needs. Treating the whole portfolio as distributable cash would overstate equity value.')
note(444,'Valuation discipline','The earnings model already includes investment returns. Adding the portfolio again would count the same economics twice. Before using a cash flow valuation, reconcile capital expenditure, restricted assets and changes in working capital to the notes.')
end()
start(7,'Forecast','Three paths for earnings through September 2031','The model compounds each income source separately. Trailing expenses before tax were INR 688 crore.','Sources  01, 02, 06, 07  |  Analyst scenarios. Years end in September. EPS holds the reported trailing EPS to group profit ratio constant.')
grid(40,144,[148,58,58,58],[['Annual growth','Bear','Base','Bull']]+[[s]+['%d%%'%v[0][j] for v in cases.values()] for j,s in enumerate(['Issuer fees','Transactions','IPO & actions','Online data','Investments','Other income'])]+[['Expenses','8%','9%','11%']],29)
label(397,155,'EARNINGS PER SHARE   /   INR')
for n in range(6):
    x=413+66*n;t(x,375,str(2026+n),10,gray,0,'center')
for name,col in zip(cases,[red,teal,blue]):
    prev=None
    for n in range(6):
        v=forecast(name,n)['eps'] if n else eps;x=413+66*n;y=350-(v-18)*4.3
        if prev:C.setStrokeColor(HexColor(col));C.setLineWidth(2);C.line(*prev,x,594-y)
        C.setFillColor(HexColor(col));C.circle(x,594-y,3,stroke=0,fill=1);prev=x,594-y
    t(750,y+4,'%.2f'%v,11,col,1)
for j,(name,col) in enumerate(zip(cases,[red,teal,blue])):t(430+108*j,402,name,11,col,1)
note(435,'How the assumptions fit together','Base issuer growth tracks the latest 12% increase. We slow event income to 5% after a strong September and assume modest cost leverage. Bear costs outgrow income as issuance fades. Bull volumes accelerate across services. Each case uses 25% tax versus 24.7% trailing.')
end()
start(8,'Valuation','What does a 56.6x earnings multiple require?','At INR 1,368, a 40x exit multiple requires 19.4% annual EPS growth to earn 12% before dividends. The base case delivers 10.0%.','Source  07 and model.py  |  Reference close 24 Dec 2026. Illustrative scenario values in INR per share. No price target or rating.')
grid(40,139,[113,102,115,85,114,111,120],[['Scenario','Sep31 EPS','EPS CAGR','Exit P/E','PV of price','PV of div.','Total PV']]+[[s,'%.2f'%r['eps'],'%.1f%%'%(((r['eps']/eps)**.2-1)*100),'%dx'%r['exit_pe'],'{:,.0f}'.format(pv(r['eps'],r['exit_pe'])),'%.0f'%dividends(s),'{:,.0f}'.format(pv(r['eps'],r['exit_pe'])+dividends(s))] for s in cases for r in [forecast(s,5)]],28)
label(40,283,'BASE EPS   /   PV OF EXIT PRICE ONLY')
for i,rate in enumerate([None,.10,.12,.14]):
    for j,pe in enumerate([None,25,35,40,45,55]):
        x=40+70*j;y=299+30*i
        v=pv(forecast('Base',5)['eps'],pe,rate) if i*j else 0
        box(x,y,68,28,(teal if v>=1200 else '#BFE6DA' if v>=900 else '#DAE5EC') if i*j else ink,2)
        s=('%d'%round(v)) if i*j else (('%dx'%pe) if j else ('%.0f%%'%(100*rate) if i else 'r / P/E'))
        t(x+34,y+18,s,11,white if v>=1200 or not i*j else ink,1,'center')
card(478,267,322,155,'A demanding starting price','The 25x, 40x and 55x exit multiples test sharp, moderate and limited compression from 56.6x. They are assumptions. Base earnings support about INR 965 including dividends. A bull outcome needs both strong growth and a premium multiple.')
note(437,'Method and timing','Discount September 2031 EPS times exit P/E to 24 December 2026 over 4.77 years at an assumed 12% annual hurdle. Add 50% of each projected year\'s EPS paid each September, discounted separately. Growth spans five September years. Totals use unrounded inputs.')
end()
start(9,'Risk monitor','What would change the conclusion?','Test the thesis against reported fees and cash generation each quarter. These thresholds are research assumptions.','Sources  01, 02, 05, 07  |  Stress tests are independent and hold other items constant. Tax assumed at 25%.')
grid(40,139,[155,184,421],[['Monitor','Starting point','Interpretation and follow-up'],['Annual issuer fees','INR 129 cr in Sep 26','Growth below 8% for two quarters would challenge the 12% base case.'],['IT expenditure','INR 52 cr vs 38 cr YoY','Track whether fee growth covers platform and security investment.'],['IPO & actions','INR 205 cr trailing','A 25% drop costs about INR 38 cr of profit before any cost savings.'],['Transaction fees','INR 253 cr trailing','A 10% realised fee cut costs about INR 19 cr of profit at flat volume.'],['Operating cash flow','103% of FY26 profit','Below 80% for two years would warrant a working capital review.']],33,10.5)
card(40,351,370,171,'Upside evidence','Issuer fees growing above 15% alongside sustained transaction growth and improving margins would support a higher path. Check whether more accounts hold securities and whether issuance stays broad across several quarters. A single IPO-heavy quarter is weak evidence.')
card(425,351,375,171,'Downside evidence','Watch for tariff changes, disrupted settlements, loss of broker relationships and persistent IT cost pressure. A major outage could affect both costs and confidence. The scenario range excludes severe operational failures and changes to the share count.')
end()
start(10,'Sources and scope','Research notes and source documents','Select a source below to open it. The accompanying CSV files preserve the figures used in this edition.','Ashwani Kumar Singh    /    Independent portfolio project    /    25 December 2026    /    NSE CDSL')
sources=[["CDSL  /  Q2 FY27 investor presentation","Business statistics and consolidated income and expenses, slides 11 and 18.","https://www.cdslindia.com/downloads/InvestorRels/Financial/CDSL_InvestorPresentation_Signed.pdf"],["CDSL  /  September 2026 results","Quarterly and half-year consolidated total income and profit, page 1.","https://www.cdslindia.com/Downloads/About/Media/Media%20Release%20-%20CDSL%20declares%20financial%20results%20for%20Q2%20and%20H1%20FY27_Updated.pdf"],["SEBI  /  Annual report 2025-26","Table 4.6, depository statistics for March 2025 and March 2026.","https://www.sebi.gov.in/reports-and-statistics/publications/aug-2026/SEBI%20ANNUAL%20REPORT%202025_26.pdf#page=76"],["CDSL  /  Issuer and RTA instructions","Chapter 6, section 6.3, annual listed issuer custody charges.","https://www.cdslindia.com/Downloads/RTA/RTA-Operating-Instructions-as-on-September-30-2026.pdf#page=43"],["CDSL  /  DP tariff schedule","Standard debit tariff, concessions and service-specific exemptions.","https://www.cdslindia.com/DP/CurrentDPs.html"],["CDSL  /  FY26 results","Consolidated FY25 and FY26 income, quarterly and annual earnings.","https://www.cdslindia.com/Downloads/About/Media/Financial%20Media%20Release_CDSL%20declares%20financial%20results%20for%20Q4%20and%20FY26.pdf"],["Screener  /  Consolidated CDSL","Historical financials, cash flows, EPS and rounded market close on 24 December 2026.","https://www.screener.in/company/CDSL/consolidated/"]]
for i,(head,desc,url) in enumerate(sources):
    y=141+40*i;box(40,y,760,38,white if i%2==0 else '#E6EEEE')
    t(50,y+23,'%02d'%(i+1),10,teal,3);t(77,y+23,head,10.5,ink,1,maxw=218)
    t(302,y+23,desc,10,gray,maxw=470);t(789,y+23,'>',11,teal,1,'right')
    C.linkURL(url,(40,594-y-38,800,594-y),relative=0,thickness=0)
note(435,'Scope and limitations','Educational research prepared with AI assistance. No investment recommendation or assurance of returns. Figures are rounded, consolidated and in INR crore unless specified. Sales exclude other income. Market data pages can change. Scenario assumptions are independent of management guidance.')
end();C.save()
