"""Rebuild source pages and refresh the public-files copy served by the local preview."""
from pathlib import Path
import runpy,shutil
R=Path(__file__).resolve().parents[1]
runpy.run_path(str(R/'scripts/build-detail-pages.py'))
destination=Path('/tmp/hieu-website-preview');destination.mkdir(exist_ok=True)
for name in ['index.html','profile.md','llms.txt']:
 shutil.copy2(R/name,destination/name)
for name in ['assets','styles','scripts','projects','stories','resume']:
 shutil.copytree(R/name,destination/name,dirs_exist_ok=True)
(destination/'content').mkdir(exist_ok=True)
shutil.copy2(R/'content/profile.json',destination/'content/profile.json')
print('Refreshed local preview files at http://127.0.0.1:4173/ (not published).')
