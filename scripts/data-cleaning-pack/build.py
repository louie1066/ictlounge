import json,re,datetime,zipfile,os
from docx import Document
from docx.shared import Pt,Cm,RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH as AL
from docx.enum.table import WD_TABLE_ALIGNMENT as TA
from docx.oxml.ns import qn
from docx.oxml import OxmlElement as OE
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment
from openpyxl.utils import get_column_letter as L
D=json.load(open('data.json')); ANS=D['ans']
NAVY,BLUE,GREEN=RGBColor(0x1F,0x4E,0x79),'2F6FB5','2E7D4F'
def shade(c,h):
    s=OE('w:shd'); s.set(qn('w:val'),'clear'); s.set(qn('w:color'),'auto'); s.set(qn('w:fill'),h); c._tc.get_or_add_tcPr().append(s)
def runs(p,t,color=None,size=None,bold=False):
    for i,x in enumerate(re.split(r'(\*\*.+?\*\*|`.+?`)',t)):
        if not x: continue
        if x[0]=='`': r=p.add_run(x[1:-1]); r.font.name='Consolas'; r._r.rPr.rFonts.set(qn('w:eastAsia'),'Consolas'); r.font.size=Pt(size or 10.5)
        else:
            b=x.startswith('**'); r=p.add_run(x.strip('*') if b else x); r.bold=b or bold
            if size: r.font.size=Pt(size)
        if color is not None: r.font.color.rgb=color
    return p
class Doc:
    def __init__(s,title,sub,name=False):
        d=s.d=Document(); sec=d.sections[0]; sec.page_width,sec.page_height=Cm(21),Cm(29.7)
        sec.left_margin=sec.right_margin=Cm(2); sec.top_margin=Cm(2.3); sec.bottom_margin=Cm(1.8)
        st=d.styles['Normal']; st.font.name='Arial'; st.font.size=Pt(11); st.element.rPr.rFonts.set(qn('w:eastAsia'),'Arial'); st.paragraph_format.space_after=Pt(6); st.paragraph_format.line_spacing=1.1
        for n,z,b,a in (('Title',24,0,2),('Heading 1',16,14,6),('Heading 2',12.5,10,4)):
            h=d.styles[n]; h.font.name='Arial'; h.font.size=Pt(z); h.font.bold=True; h.font.color.rgb=NAVY; rf=h.element.get_or_add_rPr().get_or_add_rFonts()
            for k in list(rf.attrib): del rf.attrib[k]
            for k in ('ascii','hAnsi','eastAsia','cs'): rf.set(qn('w:'+k),'Arial')
            h.paragraph_format.space_before=Pt(b); h.paragraph_format.space_after=Pt(a); h.paragraph_format.keep_with_next=True
            for e in h.element.pPr.findall(qn('w:pBdr')): h.element.pPr.remove(e)
        d.core_properties.title=title; d.core_properties.author='ComputeLounge'
        hp=sec.header.paragraphs[0]; pic=hp.add_run().add_picture('logo.png',width=Cm(4)); pic._inline.docPr.set('descr','ComputeLounge logo')
        fp=sec.footer.paragraphs[0]; fp.alignment=AL.CENTER; runs(fp,'computelounge.com   |   '+title+'   |   Page ',size=9)
        for t,x in (('begin',None),(None,'PAGE'),('end',None)):
            r=fp.add_run(); r.font.size=Pt(9)
            if t: e=OE('w:fldChar'); e.set(qn('w:fldCharType'),t)
            else: e=OE('w:instrText'); e.text=x
            r._r.append(e)
        d.add_paragraph(title,style='Title'); s.p(sub)
        if name: s.p('Name: ________________________   Class: ____________   Date: ____________')
    def h(s,t,l=1): s.d.add_heading(t,l)
    def p(s,t): return runs(s.d.add_paragraph(),t)
    def li(s,items,num=False):
        if num:   # a new list starts again at 1
            base=s.d.styles['List Number'].element.pPr.numPr.numId.val; N=s.d.part.numbering_part.element
            ab=[n for n in N.findall(qn('w:num')) if n.numId==base][0].abstractNumId.val; n=N.add_num(ab); n.add_lvlOverride(ilvl=0).add_startOverride(1)
        for i in items:
            p=runs(s.d.add_paragraph(style='List Number' if num else 'List Bullet'),i); p.paragraph_format.space_after=Pt(3)
            if num: pr=p._p.get_or_add_pPr().get_or_add_numPr(); pr.get_or_add_ilvl().val=0; pr.get_or_add_numId().val=n.numId
    def table(s,w,rows,head='D9E6F2',size=10,center=()):
        t=s.d.add_table(rows=0,cols=len(w)); t.style='Table Grid'; t.alignment=TA.CENTER; t.autofit=False
        for ri,row in enumerate(rows):
            r=t.add_row(); pr=r._tr.get_or_add_trPr(); pr.append(OE('w:cantSplit'))
            if ri==0: pr.append(OE('w:tblHeader'))
            for i,x in enumerate(row):
                c=r.cells[i]; c.width=Cm(w[i]); q=c.paragraphs[0]; q.paragraph_format.space_after=Pt(2); q.paragraph_format.space_before=Pt(2); runs(q,str(x),size=size,bold=ri==0)
                if i in center: q.alignment=AL.CENTER
                if ri==0: shade(c,head)
        for i,x in enumerate(w): t.columns[i].width=Cm(x)
        s.gap(); return t
    def gap(s,n=4): p=s.d.add_paragraph(); p.paragraph_format.space_after=Pt(0); p.paragraph_format.line_spacing=Pt(n+4)
    def box(s,title,marks,lines,col=BLUE,fill='EDF4FB'):
        t=s.d.add_table(rows=2,cols=2); t.style='Table Grid'; t.alignment=TA.CENTER; t.autofit=False
        t.columns[0].width=Cm(14); t.columns[1].width=Cm(3)
        a,b=t.rows[0].cells
        for r in t.rows: r._tr.get_or_add_trPr().append(OE('w:cantSplit')); r.cells[0].width=Cm(14); r.cells[1].width=Cm(3)
        for c,x in ((a,title),(b,marks)):
            shade(c,col); q=c.paragraphs[0]; q.paragraph_format.space_after=Pt(3); q.paragraph_format.space_before=Pt(3); q.paragraph_format.keep_with_next=True; runs(q,x,RGBColor(255,255,255),11.5,True)
        b.paragraphs[0].alignment=AL.RIGHT
        m=t.rows[1].cells[0].merge(t.rows[1].cells[1]); shade(m,fill)
        for i,x in enumerate(lines):
            q=m.paragraphs[0] if i==0 else m.add_paragraph(); q.paragraph_format.space_after=Pt(4); q.paragraph_format.space_before=Pt(3 if i==0 else 0); runs(q,x)
        s.gap()
    def note(s,x):
        t=s.d.add_table(rows=1,cols=1); t.style='Table Grid'; t.alignment=TA.CENTER; c=t.rows[0].cells[0]; c.width=Cm(17); shade(c,'FFF8DC'); q=c.paragraphs[0]; q.paragraph_format.space_before=q.paragraph_format.space_after=Pt(4); runs(q,x); s.gap()
    def save(s,f):
        z=s.d.settings.element.find(qn('w:zoom'))
        if z is not None: z.set(qn('w:percent'),'100')
        s.d.save(f)
line='_'*68
# ---------- 1 Student worksheet
w=Doc('Clean Up the Shop Sales','An online shop wants a sales report, but its data is full of mistakes. Your job is to find them, fix them and see what difference it makes.',True)
w.p('**You need:** Microsoft Excel and the file `shop-sales-messy.csv`. It has 250 records. A record is one row of data, which here is one order.')
w.note('**Total: 40 marks.** Do the tasks in order, because some tasks only work after the one before. If you are stuck, use the help sheet.')
w.h('Part 1: Get ready')
w.box('Task 1: Keep the original safe','2 marks',['Open `shop-sales-messy.csv` and save it as an Excel Workbook called `shop-sales`.','Rename the sheet **Original**. Make a copy of the sheet and call the copy **Clean**.','Do all your work on **Clean**. Do not change **Original**, because you need it in Task 10.'])
w.h('Part 2: Fix the text')
w.box('Task 2: Short forms','2 marks',['Two countries have been typed as short forms. Find **UK** and **USA** and change them to the full names, **United Kingdom** and **United States**.'])
w.box('Task 3: Spaces and capitals','6 marks',['Some words have extra spaces. Some are all in capitals or all in small letters.','Use the **TRIM** and **PROPER** functions together to fix these columns: First_Name, Last_Name, Country, Category, Product, Payment_Method and Status.','Put the fixed values back in the right columns and delete any extra columns you made.','**Watch out:** PROPER breaks the name of one product. Find it and put it right.'])
w.box('Task 4: Spelling mistakes','4 marks',['There are four spelling mistakes, one in each of these columns: Country, Category, Product and Status. Use a **filter** to find them. Then correct them.','Write the wrong spellings here:  ________________________________________________'])
w.h('Part 3: Fix the values')
w.box('Task 5: Dates','3 marks',['Three dates are in the wrong format, so Excel treats them as text and not as dates. Find them and type them again correctly.'])
w.box('Task 6: Impossible values','3 marks',['Three orders have a quantity that cannot be true. Find them and correct them. Use the unit price and the total to check the right quantity.'])
w.box('Task 7: Missing values','4 marks',['Four values are missing. Do not guess! Work out each one from the other data in the file.'])
w.table([3.2,3.2,3.2,7.4],[('Order ID','Column','Missing value','How did you work it out?')]+[('\n','','','')]*4)
w.box('Task 8: Repeated records','2 marks',['Some orders are in the file twice. Remove the repeats.','Repeated records removed: __________     Records left: __________'])
w.h('Part 4: Check and compare')
w.box('Task 9: Test your data','3 marks',['In column O, write a formula that works out what each total should be, and shows TRUE if the total in column L matches.','Every row should show TRUE. If one shows FALSE, find the mistake and fix it. Then delete column O.'])
w.box('Task 10: What difference did it make?','6 marks',['Use a formula to work out each answer twice: once on **Original** and once on **Clean**.'],GREEN,'EDF7F0')
w.table([8.2,4.4,4.4],[('Question','Original','Clean'),('a) How many orders are there?','',''),('b) How many items were sold? (add up Quantity)','',''),('c) How much money was taken? (add up Total)','',''),('d) How many orders have the status Delivered?','',''),('e) What is the total for the Clothing category?','',''),('f) How many orders came from the United Kingdom?','','')])
w.box('Task 11: Explain it','5 marks',['a) Why is it a good idea to keep a copy of the original data?',line,line,'b) Look at your answers to Task 10b. Why could they trick someone into thinking that the data is correct?',line,line,'c) Why should you not guess a missing value?',line,line,'d) What could the shop add to its order form to stop negative quantities?',line,'e) The shop used the Original file for its report. Name one problem this could cause.',line,line],GREEN,'EDF7F0')
w.h('Extra challenge')
w.li(['Make a pivot table that shows the total for each country. Which country spent the most?','Add data validation to the Quantity column so that it only takes whole numbers of 1 or more.','Use `LEFT`, `MID`, `RIGHT` and `DATE` in one formula to turn 27.02.2026 into a real date.'])
w.save('1-student-worksheet.docx')
# ---------- 2 Help sheet
h=Doc('Clean Up the Shop Sales: Help Sheet','Step-by-step help for Tasks 1 to 10. Try each task yourself first.')
def task(t,steps,note=None): h.h(t,2); h.li(steps,True); note and h.note(note)
task('Task 1: Keep the original safe',['Open the CSV file. Click **File**, then **Save As**, and choose **Excel Workbook (*.xlsx)**.','Double-click the sheet name at the bottom and type `Original`.','Right-click the sheet name. Click **Move or Copy**, tick **Create a copy** and click **OK**.','Rename the copy `Clean`.'],'If a column shows ######, it is too narrow. Double-click the line to the right of the column letter.')
task('Task 2: Short forms',['Click the letter **F** to select the Country column.','Press **Ctrl + H** to open Find and Replace. Click **Options**.','Tick **Match entire cell contents**, so that only whole cells change.','Find `UK` and replace it with `United Kingdom`. Click **Replace All**.','Do the same for `USA` and `United States`.'])
task('Task 3: Spaces and capitals',['In cell **P2** type `=PROPER(TRIM(D2))`. TRIM removes extra spaces. PROPER gives each word a capital letter.','Copy P2 across to **T2**. This covers columns D to H.','In cell **U2** type `=PROPER(TRIM(M2))` and copy it across to **V2**. This covers columns M and N.','Select P2 to V2 and copy them down to row 251.','Copy P2:T251. Right-click **D2** and choose **Paste Special**, then **Values**.','Copy U2:V251. Paste the values at **M2**.','Delete columns P to V.','PROPER has changed `USB Cable` to `Usb Cable`. Use Find and Replace to put it right. Tick **Match case** this time.'],'Paste **Values**, not a normal paste. A normal paste would copy the formulas, and they would stop working.')
task('Task 4: Spelling mistakes',['Click any cell in the data. On the **Data** tab, click **Filter**.','Click the arrow at the top of the Country column. The list shows each different value once, so a wrong spelling is easy to see.','Untick **Select All**, tick the wrong spelling and click **OK**. Correct the cell.','Clear the filter. Do the same for Category, Product and Status.'])
task('Task 5: Dates',['Click the arrow at the top of the Order_Date column. The real dates are grouped by year. The three wrong ones are listed separately, with dots in them.','Tick only the wrong ones and click **OK**.','Type each date again. For example, change `27.02.2026` to `27-Feb-2026`.','Clear the filter. In an empty cell, type `=COUNT(B2:B251)`. The answer should be 250, because COUNT only counts numbers and real dates. Then delete that formula.'])
task('Task 6: Impossible values',['Click the arrow at the top of the Quantity column. Choose **Number Filters**, then **Less Than**, and type `1`.','Look at the unit price, discount and total to see what the quantity should be.','Correct the three cells. Clear the filter.'])
task('Task 7: Missing values',['Use the filter arrow on each column and tick only **(Blanks)**. The gaps are in First_Name, Country, Product and Total.','**Name or country:** filter by the same Customer_ID. The customer has other orders.','**Product:** look for another product with the same category and unit price.','**Total:** multiply the unit price by the quantity, then take off the discount. For row 144: `=ROUND(I144*J144*(100-K144)/100,2)`'])
task('Task 8: Repeated records',['Clear every filter. Click any cell in the data.','On the **Data** tab, click **Remove Duplicates**.','Leave every column ticked and click **OK**. Excel tells you how many it removed.'],'Do this after the other fixes. If one copy still had a mistake, Excel would think that the two records were different.')
task('Task 9: Test your data',['In cell **O2** type `=ROUND(I2*J2*(100-K2)/100,2)=ROUND(L2,2)` and copy it down to the last record.','In an empty cell, type `=COUNTIF(O2:O246,FALSE)`. The answer should be 0.','Delete the test formulas.'])
h.h('Task 10: What difference did it make?',2)
h.table([5,12],[('To find','Function to use'),('a) Number of orders','`COUNTA` on the Order_ID column, without the heading'),('b) and c) Items and money','`SUM`'),('d) and f) Orders that match','`COUNTIF(range,"word")`'),('e) Total for one category','`SUMIF(category range,"Clothing",total range)`')])
h.p('Original has data in rows 2 to 251. Clean has data in rows 2 to 246.')
h.save('2-help-sheet.docx')
# ---------- 3 Teacher guide
g=Doc('Clean Up the Shop Sales: Teacher Guide','A practical Excel lesson on finding and fixing mistakes in data, with a plan, answers and mark scheme.')
g.h('At a glance')
g.table([4.2,12.8],[('Item','Details'),('Who it is for','Age 13 and over. Students should already know SUM, COUNTIF and how to copy a formula.'),('Time','Two lessons of about 50 minutes. For one lesson, leave out Tasks 9 to 11.'),('You need','Microsoft Excel on a computer. The steps are written for Windows.'),('The data','250 made-up orders with 29 mistakes: 24 wrong or missing values and 5 repeated records.')])
g.p('**By the end, students can:**')
g.li(['find mistakes in data with filters, functions and a test formula','fix text with TRIM, PROPER and Find and Replace','work out a missing value from other records','explain why clean data matters'])
g.h('What is in the pack')
g.table([5.6,11.4],[('File','Use'),('1-student-worksheet.docx','Tasks 1 to 11 and an extra challenge, 40 marks'),('2-help-sheet.docx','Step-by-step help for students who need it'),('3-teacher-guide.docx','This guide'),('4-answers.xlsx','Clean data, list of mistakes, and Task 10 answers with formulas'),('shop-sales-messy.csv','The file for students')])
g.h('Lesson plan')
g.table([2.6,14.4],[('Time','Lesson 1'),('5 min','Starter: show UK, United Kingdom and "united kingdom ". Ask how many countries a computer would count.'),('10 min','Task 1 together. Explain why the original must stay unchanged.'),('30 min','Tasks 2 to 5. Show Task 3 on the board first, because it is the hardest.'),('5 min','Review: which mistakes were easy to see, and which needed a tool?')])
g.table([2.6,14.4],[('Time','Lesson 2'),('20 min','Tasks 6 to 8. Ask students to explain how they worked out each missing value.'),('20 min','Tasks 9 and 10. Students compare the original with the clean data.'),('10 min','Task 11, then discuss 10b together.')])
g.h('Support and challenge'); g.d.paragraphs[-1].paragraph_format.page_break_before=True
g.li(['**Support:** give out the help sheet from the start, or have students work in pairs.','**Core:** use the worksheet only, with the help sheet on request.','**Challenge:** give out only the messy file, without the worksheet, and ask students to find all 29 mistakes.'])
g.h('Things to look out for')
g.li(['**Order matters.** UK and USA must be changed before Task 3, because PROPER turns them into Uk and Usa.','**Filters ignore capitals.** A filter list does not show "headphones" separately from "Headphones". This is why Task 3 uses a formula.','**Dates.** On a computer whose region uses dots in dates, Excel may turn 27.02.2026 into a real date by itself. If so, skip Task 5 and give the 3 marks.','**The totals of 10b are the same.** The three negative quantities take off 14 items, and the five repeated orders add 14. This is a good point to discuss.' ])
g.h('Answers and mark scheme')
yes=[a for a in ANS]
def rows(k): return [a for a in ANS if a[3]==k]
g.table([1.6,13.4,2],[('Task','Answer','Marks'),
('1','Saved as an Excel Workbook (1). Sheets called Original and Clean, with Original unchanged (1).','2'),
('2','ORD000128 is United Kingdom (1). ORD000189 is United States (1).','2'),
('3','Correct formula such as `=PROPER(TRIM(D2))`: TRIM (1), PROPER (1). Used on all seven columns and all rows (1). Values pasted back (1). Extra columns deleted (1). USB Cable put right (1).','6'),
('4','1 mark each: Keyna to Kenya, Colthing to Clothing, Jcaket to Jacket, Dleivered to Delivered.','4'),
('5','1 mark each: ORD000044 is 27 February 2026, ORD000102 is 25 May 2026, ORD000239 is 14 December 2026.','3'),
('6','1 mark each: ORD000060 is 1, ORD000120 is 1, ORD000173 is 5.','3'),
('7','1 mark each, with a sensible reason. ORD000010: Product is Desk Lamp, the only Home product that costs 24.50. ORD000070: Country is Thailand, from other orders by customer C00008. ORD000140: Total is 80.87, from 29.95 x 3 less 10%. ORD000200: First_Name is Amir, from other orders by customer C00011.','4'),
('8','5 removed (1). 245 left (1).','2'),
('9','Formula works out price x quantity less the discount (1). Compares it with the total (1). Every row shows TRUE (1).','3'),
('10','1 mark for each row with both answers correct. See the next table.','6'),
('11','1 mark for each part. See below.','5'),('','**Total**','**40**')],center=(2,))
g.h('Task 10 answers',2); g.d.paragraphs[-1].paragraph_format.page_break_before=True
g.table([7.4,4.8,4.8],[('Question','Original','Clean'),('a) Orders','250','245'),('b) Items sold','462','462'),('c) Money taken','10,393.26','10,158.77'),('d) Delivered','222','220'),('e) Clothing total','1,987.76','1,902.16'),('f) United Kingdom','20','21')])
g.h('Task 11 sample answers',2)
g.li(['**a)** You can go back to it if you make a mistake, or compare it with the clean data.','**b)** Both answers are 462. The negative quantities cancelled out the repeated orders, so the total looks right even though the data is wrong.','**c)** A wrong guess adds a new mistake, and nobody would know that it was a guess.','**d)** A validation rule (range check) that only accepts whole numbers of 1 or more.','**e)** For example: the shop would think it took 234.49 more than it did, or it would send an order twice, or it would order the wrong stock.'])
g.h('Extra challenge answers',2)
g.li(['Germany spent the most: 895.60.','Data, Data Validation, Whole number, greater than or equal to 1.','If the text is in B46: `=DATE(RIGHT(B46,4),MID(B46,4,2),LEFT(B46,2))`'])
g.d.add_page_break()
g.h('All 29 mistakes',2)
g.p('Row numbers are for the original file, before anything is sorted or removed. The answers workbook has the same list.')
vis=lambda s:'(empty)' if s=='' else '"'+s+'"' if s!=s.strip() else s
g.table([1.3,2.6,3.3,4,2.8,3],[('Row','Order ID','Column','Mistake','In the file','Correct')]+[(a[0],a[1],'Whole row' if a[2]=='All' else a[2],a[3],'-' if a[2]=='All' else vis(str(a[4])),'Remove' if a[2]=='All' else a[5]) for a in ANS],size=9)
g.h('More data like this')
g.p('Make new files, clean or messy, with the free Random Data Generator: computelounge.com/tools/random-data-generator.html. Each messy file comes with a clean copy and a list of mistakes.')
g.save('3-teacher-guide.docx')
# ---------- 4 Answers workbook
wb=Workbook(); H=D['m'][0]
hd=Font(name='Arial',bold=True,color='FFFFFF'); hf=PatternFill('solid',fgColor='1F4E79'); bf=Font(name='Arial',size=10); mark=PatternFill('solid',fgColor='FFF2CC')
def typed(h,v):
    v=str(v)
    if h=='Order_Date' and re.match(r'\d{4}-',v): return datetime.date.fromisoformat(v)
    if h in('Quantity','Discount_Percent') and v: return int(v)
    if h in('Unit_Price','Total') and v: return float(v)
    return v or None
def sheet(ws,R,fixed=None):
    ws.append(R[0])
    for r in R[1:]: ws.append([typed(h,v) for h,v in zip(R[0],r)])
    for row in ws.iter_rows():
        for c in row:
            c.font=bf
            if c.row>1 and R[0][c.column-1]=='Order_Date': c.number_format='yyyy-mm-dd'
            if c.row>1 and R[0][c.column-1] in('Unit_Price','Total'): c.number_format='0.00'
            if fixed and c.row>1 and (ws.cell(c.row,1).value,R[0][c.column-1]) in fixed: c.fill=mark
    finish(ws)
def finish(ws):
    for c in ws[1]: c.font=hd; c.fill=hf
    ws.freeze_panes='A2'
    for i,col in enumerate(ws.columns,1): ws.column_dimensions[L(i)].width=min(40,max(len(str(c.value or '')) for c in col)+3)
c=wb.active; c.title='Clean'; sheet(c,D['cl'],{(a[1],a[2]) for a in ANS if a[2]!='All'}); c.auto_filter.ref=c.dimensions
o=wb.create_sheet('Original'); sheet(o,D['m'])
m=wb.create_sheet('Mistakes'); m.append(['Row in original','Order ID','Column','Mistake','Value in file','Correct value'])
for a in ANS: m.append([a[0],a[1],'Whole row' if a[2]=='All' else a[2],a[3],'-' if a[2]=='All' else vis(str(a[4])),'Remove this row' if a[2]=='All' else str(a[5])])
for row in m.iter_rows():
    for x in row: x.font=bf; x.alignment=Alignment(horizontal='left')
finish(m)
t=wb.create_sheet('Task 10'); t.append(['Question','Original','Clean'])
for q,f in (('a) Orders','COUNTA({}!A2:A{})'),('b) Items sold','SUM({}!J2:J{})'),('c) Money taken','SUM({}!L2:L{})'),('d) Delivered','COUNTIF({}!N2:N{},"Delivered")'),('e) Clothing total','SUMIF({0}!G2:G{1},"Clothing",{0}!L2:L{1})'),('f) United Kingdom','COUNTIF({}!F2:F{},"United Kingdom")')):
    t.append([q,'='+f.format('Original',251),'='+f.format('Clean',246)])
t.append(['Task 9: totals that do not match (should be 0 on Clean)',None,'=SUMPRODUCT(--(ROUND(Clean!I2:I246*Clean!J2:J246*(100-Clean!K2:K246)/100,2)<>ROUND(Clean!L2:L246,2)))'])
for row in t.iter_rows():
    for x in row:
        x.font=bf
        if x.row in(4,6) and x.column>1: x.number_format='#,##0.00'
finish(t); t.column_dimensions['A'].width=54; t.column_dimensions['B'].width=t.column_dimensions['C'].width=16
c['P1']='Yellow cells are the ones that were corrected.'; c['P1'].font=Font(name='Arial',bold=True); wb.active=0
wb.save('4-answers.xlsx')
