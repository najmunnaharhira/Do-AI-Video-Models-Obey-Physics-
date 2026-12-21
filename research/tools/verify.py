"""Check local handoff and record results only after successful verification."""
from pathlib import Path
import csv, json, re, subprocess, sys
root=Path(__file__).resolve().parents[1]
def content(name):
    return (root/name).read_text(encoding="utf-8-sig")
def run(*args):
    p=subprocess.run([sys.executable,"-B",*args],cwd=root,capture_output=True,text=True,check=True)
    return (p.stdout+p.stderr).strip()
test=run("-m","unittest","discover","-s","tools","-p","test_*.py","-v")
counts=run("tools/study.py","counts","data/attempts.csv")
media=run("tools/study.py","inventory",".")
tasks=json.loads(content("R03_tasks.json"))
assert len({i["id"] for i in tasks})==len(tasks)
assert len(re.findall(r"(?m)^\| [MFO]\d\d ",content("21_data_or_stimulus_spec.md")))==11
assert len(re.findall(r"(?m)^\| P\d{3} / C",content("04_evidence_matrix_batch_1.md")))==10
for path in root.glob("*.md"):
    for link in re.findall(r"\]\(([^)]+\.md)\)",path.read_text(encoding="utf-8-sig")):
        if "://" not in link and link!="35_execution_log.md":
            assert (path.parent/link).is_file(),str(path)+" -> "+link
log="# Execution and validation log\n\nLocal software verification, using Python "+sys.version.split()[0]+". These software checks cover the repository. See [archive screening](36_results_and_validation.md) for the separate visual review.\n\nVerified ten evidence rows, eleven task rows, local Markdown links and unique backlog IDs. The following outputs are from actual commands run in the research directory.\n"
for cmd,output in [("python -B -m unittest discover -s tools -p test_*.py -v",test),("python tools/study.py counts data/attempts.csv",counts),("python tools/study.py inventory .",media)]:
    log+="\n```text\n"+cmd+"\n"+output+"\n```\n"
(root/"35_execution_log.md").write_text(log,encoding="utf-8")
print(log)
