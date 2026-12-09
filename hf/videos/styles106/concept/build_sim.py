from pathlib import Path
H = Path(__file__).parent
kit = (H.parents[1] / 'styles_update' / 'skill_master' / 'styles' / 'simulate-kit.js').read_text()
s = (H / 'sim_apophis.src.html').read_text().replace('/*KIT*/', kit)
(H / 'sim_apophis.html').write_text(s); print('ok')
