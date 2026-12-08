from pathlib import Path
import re, subprocess
mods = Path(r"F:\GAMMA\mods")
vanilla = Path("reference/anomaly-1.5.3/configs")
def read(p):
    return p.read_text(encoding="cp1251",errors="replace")
def candidate_files(root):
    result = subprocess.run(["rg", "-il", "-g", "*.ltx", r"^\s*(kind\s*=\s*i_medical|eat_satiety\s*=|eat_thirstiness\s*=)", str(root)], capture_output=True, text=True, encoding="utf-8")
    return [Path(p) for p in result.stdout.splitlines()]
keys = {"kind", "eat_satiety", "eat_thirstiness"}
def parse(p):
    name, parents, data, mode = None, [], {}, ""
    for raw in read(p).splitlines():
        line = raw.split(";", 1)[0].strip()
        if m := re.match(r"^([!@]*)\[\s*([^\]]+?)\s*\]\s*(?::\s*(.*))?", line):
            if name and data:
                yield (name,parents,data,mode)
            mode, name, parents = m.group(1), m.group(2), [i.strip() for i in (m.group(3) or "").split(",") if i.strip()]
            data = {}
        elif name and "=" in line:
            k, v = (i.strip() for i in line.split("=",1))
            if k in keys:
                data[k]=v
    if name and data:
        yield (name,parents,data,mode)
base_files = candidate_files(vanilla)
install_files = candidate_files(mods)
def calc(profile, mirror=None):
    if mirror:
        pack_files = [p for p in candidate_files(mirror) if p.name.startswith("mod_system_")]
        full_files, mod_files = base_files, pack_files
    else:
        order = {name[1:]: i for i,name in enumerate(read(Path(r"F:\GAMMA\profiles")/profile/"modlist.txt").splitlines()) if name.startswith("+")}
        winners = {}
        for path in install_files:
            rel = path.relative_to(mods)
            if rel.parts[0] in order and rel.parts[1:3] == ("gamedata", "configs"):
                key = tuple(x.lower() for x in rel.parts[3:])
                if key not in winners or order[rel.parts[0]] < order[winners[key].relative_to(mods).parts[0]]:
                    winners[key] = path
        full_files = [p for p in base_files if tuple(str(p.relative_to(vanilla)).lower().split("\\")) not in winners] + [p for p in winners.values() if not p.name.startswith("mod_")]
        mod_files = [p for p in winners.values() if p.name.startswith("mod_system_")]
    sections, relationships, sources = {}, {}, {}
    for p in full_files + sorted(mod_files,key=lambda p:p.name.lower()):
        for name, parents, vals, mode in parse(p):
            if parents: relationships[name] = parents
            sections.setdefault(name,{}).update(vals)
            sources.setdefault(name,{}).update({k:p.name for k in vals})
    def lookup(name, ancestors=()):
        if name in ancestors: return {}
        out = {}
        for parent in relationships.get(name, []):
            out.update(lookup(parent, ancestors+(name,)))
        out.update(sections.get(name,{}))
        return out
    found = {}
    for name in sorted(sections):
        vals = lookup(name)
        if vals.get("kind") != "i_medical":
            continue
        sat = float(vals.get("eat_satiety",0))
        thirst = float(vals.get("eat_thirstiness",0))
        if sat < 0 or thirst > 0:
            found[name] = (min(sat,0),max(thirst,0))
    return found
base = calc("G.A.M.M.A")
print("BASE", len(base))
for k,v in base.items(): print(k,*v)
for label, current in [("ACTIVE",calc("v34 - fatal error mod setup")), ("MAIN",calc(None,Path("reference/repos/gamma-main/G.A.M.M.A"))), ("DEV2",calc(None,Path("reference/repos/gamma-dev2/G.A.M.M.A")))]:
    print(label,len(current))
    for k in sorted(base.keys() | current.keys()):
        if base.get(k)!=current.get(k): print(k, base.get(k), current.get(k))
