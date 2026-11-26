from pathlib import Path
from html import escape
def figure(name,title, subtitle, rows):
    body=[]
    def tx(x,y,s,n=23,fill='#122533',weight=400):
        return f'<text x="{x}" y="{y}" font-family="DejaVu Sans,sans-serif" font-size="{n}" fill="{fill}" font-weight="{weight}">{escape(s)}</text>'
    body += [tx(48,56,title,34,weight=700),tx(48,94,subtitle,20)]
    for row, cells in enumerate(rows):
        y=125+row*130
        for col,(tag,line1,line2) in enumerate(cells):
            x=48+col*370
            body += [f'<rect x="{x}" y="{y}" width="332" height="99" rx="10" fill="{["#e5edf2","#dcece8","#f6e9d7"][col]}" stroke="#647887"/>',tx(x+16,y+29,tag,21,weight=700),tx(x+16,y+58,line1,18),tx(x+16,y+81,line2,18)]
            if col<len(cells)-1:
                body.append(f'<path d="M{x+337} {y+50}h24 l-8 -7 m8 7 l-8 7" fill="none" stroke="#334c5c" stroke-width="2"/>')
    height=125+len(rows)*130
    text=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1168 {height}" width="1168" height="{height}"><rect width="100%" height="100%" fill="#fbfcfd"/>' + ''.join(body) + '</svg>'
    Path(__file__).with_name(f'{name}.svg').write_text(text)
figure('document-evidence','Two sources, two kinds of evidence','The same facet can describe different observations. Keep the source attached.',[
  [('job posting','Duties and requirements','One bullet or paragraph'),('mode + facet','What demand is stated?','Separate duties from proxies'),('allowed inference','Employer text names a demand','Not what workers actually do')],
  [('syllabus','Objectives and assignments','One attributable unit'),('evidence + facet','What evidence is given?','Claimed, practised or assessed'),('allowed inference','Course plan describes an act','Not evidence of learning')]
])
figure('validation-workflow','Freeze the instrument before comparing coders','Top: current reliability design. Bottom: proposed reference study.',[
  [('development','Pilot disagreements inform','an explicit codebook version'),('independent rating','One copy per coder; no','answers or cross-talk'),('agreement','Match rates, kappa, and','facet-specific disagreements')],
  [('new document sample','Hold out whole employers or','course families before coding'),('human reference','Reference and test coders','rate the same held-out text'),('validity checks','Compare to adjudicated labels','and report abstention')]
])
