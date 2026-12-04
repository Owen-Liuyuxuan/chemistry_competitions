"""Create the same portable static archive for local preview and GitHub Pages."""
from pathlib import Path
import json,shutil,subprocess
from teaching import assemble, load_catalog, write_json
R=Path(__file__).resolve().parents[1];out=R/'dist';out.mkdir(exist_ok=True)
for name in ['index.html','style.css','app.js']:shutil.copy2(R/'web'/name,out/name)
(out/'data').mkdir(exist_ok=True);shutil.copy2(R/'catalog/catalog.json',out/'data/catalog.json')
teaching=assemble(*load_catalog())
write_json(out/'data/teaching.json', teaching)
# Tie a deployed archive to its source without relying on the hosting platform.
try:
 revision=subprocess.check_output(['git','rev-parse','HEAD'],cwd=R,text=True).strip()
 dirty=bool(subprocess.check_output(['git','status','--porcelain'],cwd=R,text=True).strip())
except (OSError,subprocess.CalledProcessError):
 revision=None;dirty=None
write_json(out/'data/build.json', {'source_revision':revision,'source_dirty':dirty,
 'repository':'https://github.com/Owen-Liuyuxuan/chemistry_competitions',
 'questions':len(teaching),'student_guides':sum('guide' in row for row in teaching.values()),
 'reviews':sum('review' in row for row in teaching.values())})
# Only PDF originals referenced by catalog are copied; raw page images remain in source archive.
rows=json.loads((R/'catalog/resources.json').read_text(encoding='utf-8'))
for row in rows:
 if row.get('local_path'):
  src=R/row['local_path'];target=out/row['local_path'];target.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(src,target)
if (out/'derived').exists():shutil.rmtree(out/'derived')
shutil.copytree(R/'derived',out/'derived')
(out/'.nojekyll').touch();print('Built',out)
