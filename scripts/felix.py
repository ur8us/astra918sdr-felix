#!/usr/bin/env python3
"""Portable entry points for the saved Felix design; Python 3.10+."""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
BOARD = ROOT / 'KiCAD/astra918sdr-felix.kicad_pcb'
SCHEMATIC = BOARD.with_suffix('.kicad_sch')


def run(args, cwd=ROOT, env=None):
    print('Running:', ' '.join(map(str, args)), flush=True)
    subprocess.run(list(map(str, args)), cwd=cwd, env=env, check=True, timeout=300)


def environment():
    env = os.environ.copy()
    # KiCad keeps versioned model variable names in old designs. Resolve all
    # versions used by this board to the same shipped, checksum-listed models.
    for version in (7, 9, 10, 11):
        env[f'KICAD{version}_3DMODEL_DIR'] = str(ROOT / 'KiCAD/models')
    env['FELIX_FONT_DIR'] = str(ROOT / 'Enclosure/fonts') + os.sep
    return env


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('action', choices=['pdf', 'open', 'board-step', 'enclosure'])
    p.add_argument('--kicad-cli', default=os.environ.get('KICAD_CLI', 'kicad-cli'))
    p.add_argument('--kicad', default=os.environ.get('KICAD', 'kicad'))
    p.add_argument('--freecad', default=os.environ.get('FREECAD', 'FreeCAD'))
    p.add_argument('--freecad-console', default=os.environ.get('FREECAD_CONSOLE', 'FreeCADCmd'))
    a = p.parse_args()
    env = environment()
    if a.action == 'open':
        # Launch a new KiCad manager process to inherit these model paths.
        run([a.kicad, BOARD.with_suffix('.kicad_pro')], env=env)
        return
    if a.action == 'pdf':
        out = ROOT / 'docs/astra918sdr-felix-schematic.pdf'
        out.parent.mkdir(exist_ok=True)
        run([a.kicad_cli, 'sch', 'export', 'pdf', '--black-and-white',
             '--no-background-color', '--exclude-pdf-property-popups',
             '-o', out, SCHEMATIC], env=env)
        return
    stage = ROOT / 'Enclosure/build/rebuild'
    stage.mkdir(parents=True, exist_ok=True)
    (stage / 'build').mkdir(exist_ok=True)
    (stage / 'Print').mkdir(exist_ok=True)
    run([a.kicad_cli, 'pcb', 'export', 'step', '--force', '--subst-models',
         '--no-dnp', '--require-refs', 'D1,D8,J2,J6,J9,TR1,U6', '--model-report', stage / 'build/parts.json',
         '-o', stage / 'build/board.step', BOARD], env=env)
    report = json.loads((stage / 'build/parts.json').read_text())
    if report.get('missing_required_refs'):
        raise RuntimeError('Required models missing: ' + str(report['missing_required_refs']))
    if a.action == 'board-step':
        return
    # Build in scratch space; verify before replacing any delivered models.
    for src in (ROOT / 'Enclosure').glob('*.py'):
        shutil.copy2(src, stage / src.name)
    shutil.copy2(ROOT / 'Enclosure/assembly.FCMacro', stage / 'assembly.FCMacro')
    models = [m for m in report['models'] if m['ref'] == 'D1' and m['status'] == 'included']
    if len(models) != 1:
        raise RuntimeError('Expected exactly one included D1 model')
    src = Path(models[0]['resolved_path'])
    shutil.copy2(src, stage / 'build' / src.name)
    env.pop('DISPLAY', None)
    env.pop('WAYLAND_DISPLAY', None)
    env['QT_QPA_PLATFORM'] = 'offscreen'
    run([a.freecad, stage / 'assembly.FCMacro'], cwd=stage, env=env)
    run([a.freecad_console, '-c', "exec(open('verify.py').read())"], cwd=stage, env=env)
    for stem in ['Felix'] + ['Print/' + n for n in ('Base', 'Shell', 'Front', 'Rear', 'Guard')]:
        for suffix in ('.FCStd', '.step', '.stl'):
            src = stage / (stem + suffix)
            if src.exists():
                shutil.copy2(src, ROOT / 'Enclosure' / (stem + suffix))
    print('Verified enclosure outputs installed. Log:', stage / 'build/assembly.log')


if __name__ == '__main__':
    try:
        main()
    except (OSError, subprocess.SubprocessError, RuntimeError) as error:
        sys.exit(str(error))
