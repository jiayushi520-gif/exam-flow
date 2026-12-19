import tempfile,json,base64
from pathlib import Path
from build import build
with tempfile.TemporaryDirectory() as tmp:
    src=Path(tmp)/'demo.json'
    out=Path(tmp)/'out'
    q=dict(题目='下图所示的组织形式是？',题型='单选',选项=['职能','产品'],答案='A',章节='测试',来源='样题')
    for path in [[],['missing.png']]:
        src.write_text(json.dumps([dict(q,配图=path)]))
        try: build(src,out)
        except ValueError as e: assert '第1题' in str(e)
        else: raise AssertionError('缺图未拦截')
    png='iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mNk+A8AAQUBAScY42YAAAAASUVORK5CYII='
    (src.parent/'a.png').write_bytes(base64.b64decode(png))
    q['配图']='a.png'
    src.write_text(json.dumps([q,q,dict(q,配图=['a.png','a.png']),dict(q,题目='如图说明理由',题型='简答',选项=[],答案='测试')]))
    build(src,out)
    assert (out/'index.html').read_text().count(png)==4
    assert png in (out/'recall.html').read_text()
