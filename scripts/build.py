import sys,json,re,html,hashlib,csv
from pathlib import Path

def build(src,dest):
    data=json.loads(Path(src).read_text(encoding='utf8'))
    name=(data.get("name") if isinstance(data,dict) else None) or Path(src).stem
    if isinstance(data,dict):
        data=data['rows']
    bank={}
    for n,r in enumerate(data,1):
        q,a,t=[r[k].strip() for k in ('题目','答案','题型')]
        opts=r.get('选项',[r[k] for k in 'ABCDEF' if r.get(k)])
        if not q or not a or not r.get('章节') or not r.get('来源'):
            raise ValueError(f'第{n}题缺字段')
        if t in ('单选','多选','判断'):
            if not 2<=len(opts)<=26 or not re.fullmatch('[A-Z]+',a) or max(map(ord,a))-65>=len(opts) or len(set(a))!=len(a) or (len(a)>1)!=(t=='多选'):
                raise ValueError(f'第{n}题选项或答案异常')
            a=''.join(sorted(a))
        elif opts or t not in ('简答','论述','案例分析','名词解释','填空'):
            raise ValueError(f'第{n}题题型异常')
        key=re.sub(r'\s+',' ',q).rstrip('？?')
        item=[q,opts,a,t,r['章节'],r.get('解析',''),r['来源']]
        if key in bank:
            if bank[key][1:4]!=item[1:4]:
                raise ValueError(f'第{n}题存在冲突，请核对')
            bank[key][6]+=' / '+item[6]
        else:
            bank[key]=item
    if not bank: raise ValueError('空题库')
    out=Path(dest)
    out.mkdir(parents=True,exist_ok=False)
    raw=json.dumps(list(bank.values()),ensure_ascii=False)
    page=Path(__file__).with_name('template.html').read_text(encoding='utf8')
    (out/'index.html').write_text(page.replace('BANK_ID',hashlib.sha256(raw.encode()).hexdigest()).replace('BANK_DATA',raw.replace('<',r'\u003c')),encoding='utf8')
    with (out/'anki.txt').open('w',encoding='utf8',newline='') as f,(out/'默写.txt').open('w',encoding='utf8') as w:
        f.write('#separator:tab\n#html:true\n')
        writer=csv.writer(f,delimiter='\t')
        for i,(q,o,a,*_) in enumerate(bank.values(),1):
            if o: continue
            writer.writerow([html.escape(x).replace('\n','<br>') for x in (q,a)])
            w.write(f'{i}. {q}\n'+'________________\n'*len(a.splitlines())+'自评 ____  漏点 ____\n\n')
    root=Path(__file__).parent
    questions=[[q,a,f'Q{i}',len(a.splitlines())] for i,(q,opts,a,*_) in enumerate(bank.values(),1) if not opts]
    payload=json.dumps({name:questions},ensure_ascii=False).replace('<',r'\u003c')
    page=(root/'recall.html').read_text(encoding='utf8').replace('bank=BANK','bank='+payload,1)
    scripts=[(root/'vendor'/file).read_text(encoding='utf8') for file in ('sql-asm.js','fflate.js')]
    scripts.append((root/'deck.js').read_text(encoding='utf8').replace('EMPTY_DB',(root/'empty-db.b64').read_text().strip()))
    for_script=''.join('<script>'+js.replace('</script',r'<\/script')+'\n</script>' for js in scripts)
    (out/'recall.html').write_text(page.replace('</html>',for_script+'</html>'),encoding='utf8')
    print(len(bank),'题，合并',len(data)-len(bank),'条')

if __name__=='__main__':
    build(*sys.argv[1:])
