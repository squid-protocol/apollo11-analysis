import json, sys
rows=[r for r in json.load(open(sys.argv[1])) if r[1]+r[2]>0]
rows.sort(key=lambda r:(-r[5], r[0]))
def nice(n):
    t=n.replace('_',' ').title()
    for a,b in (('Agc','AGC'),('Imu','IMU'),('P20 P25','P20-P25'),('P30 P37','P30-P37'),('P40 P47','P40-P47'),('P51 P53','P51-P53'),('P34 35 P74 75','P34-35/P74-75'),('R60 62','R60-62')): t=t.replace(a,b)
    return t
data=','.join("{file:'%s', pct:%d, c:%d, l:%d}"%(nice(r[0]),round(r[5]*100),r[1],r[2]) for r in rows)
code=("export default () => <claude.Visualize data-claude-component='file-overlap' sources={{rows:{kind:'data', data:["+data+"]}}}>{({rows, datum}) => { const x0 = 300, w = 340, y0 = 92, h = 17; const same = rows.filter(r => r.pct >= 90).length; const H = y0 + rows.length * h + 40; "
"return <svg viewBox={`0 0 760 ${H}`} role='img' aria-label='Shared system files match routine for routine; mission files do not' fontSize='11'>"
"<text data-claude-text-id='title' x='0' y='24' fontSize='16' fill='var(--cds-text-primary)'>Shared system files match routine for routine; mission files do not</text>"
"<text x='0' y='46' fill='var(--cds-text-secondary)'>{`Routine names shared by Comanche055 and Luminary099 in each file both contain (${rows.length} files, ${same} at 90% or more)`}</text>"
"<g data-claude-anchor='x-axis'>{[0, 50, 100].map(v => <g key={v}><line x1={x0 + v / 100 * w} x2={x0 + v / 100 * w} y1={y0 - 14} y2={H - 30} stroke='var(--cds-chart-grid)' /><text x={x0 + v / 100 * w} y={y0 - 20} textAnchor='middle' fill='var(--cds-text-secondary)'>{`${v}%`}</text></g>)}</g>"
"<g data-claude-anchor='bars'>{rows.map((r, i) => <g key={r.file}><text x={x0 - 8} y={y0 + i * h + 11} textAnchor='end' fill='var(--cds-text-primary)'>{r.file}</text>"
"<rect x={x0} y={y0 + i * h + 2} width={Math.max(1, r.pct / 100 * w)} height={h - 5} fill={r.pct >= 90 ? 'var(--cds-chart-categorical-1)' : 'var(--cds-chart-muted)'} {...datum(r, 'pct')}><title>{`${r.file}: ${r.pct}% of routine names shared; ${r.c} routines in Comanche, ${r.l} in Luminary`}</title></rect>"
"<text x={x0 + r.pct / 100 * w + 6} y={y0 + i * h + 11} fill='var(--cds-text-secondary)' {...datum(r, 'pct')}>{`${r.pct}%  (${r.c} / ${r.l})`}</text></g>)}</g>"
"<text data-claude-text-id='note' x='0' y={H - 8} fill='var(--cds-text-secondary)'>Blue: 90% or more of routine names shared. In brackets: routines in Comanche / Luminary.</text>"
"</svg>; }}</claude.Visualize>;")
json.dump(code, open(sys.argv[2],'w'))
print(len(rows), len(code))
