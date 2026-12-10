import sys
p=sys.argv[1];t=open(p).read()
subs=[
 ("readerPaused = readStored() !== 'live';","readerPaused = readStored() === 'still'; /* career-partner: Live by default, Still remembered */"),
 ("if (readerPaused) localStorage.removeItem(STORAGE_KEY);","if (readerPaused) localStorage.setItem(STORAGE_KEY, 'still');"),
 # OS 'reduce motion' (Windows: Animation effects off) must not lock the diagram in Still nor disable the button
 ("return !rendering && !!(motionQuery && motionQuery.matches);","return false; /* career-partner: reader's Live/Still button decides */"),
 ("var rendering = html.hasAttribute('data-motion-render');\n      if (rendering) {","var rendering = html.hasAttribute('data-motion-render');\n      if (true) { /* career-partner: neutralize reduced-motion CSS so Live works */"),
("html.setAttribute('data-ambient-motion', flowCount ? (suppressed ? 'paused' : 'running') : 'empty');","html.setAttribute('data-ambient-motion', flowCount ? 'paused' : 'empty'); /* career-partner: no box glow, signal dots only */"),
]
for a,b in subs:
  if t.count(b)==1: continue
  assert t.count(a)==1,(a,t.count(a)); t=t.replace(a,b)
open(p,'w').write(t);print('patched')
