from pathlib import Path
p=Path(__file__).parent
s=(p/"template.html").read_text()
(p/"index.html").write_text(s.replace("__META__",(p/"meta.json").read_text()).replace("__DATA__",(p/"data.json").read_text()))
