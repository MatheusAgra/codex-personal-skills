#!/usr/bin/env python3
"""Install personal skills and merge global instructions. Python 3.9+."""
import argparse
import os
from pathlib import Path
import shutil
from datetime import datetime, timezone

START = '<!-- codex-personal-skills:start -->'
END = '<!-- codex-personal-skills:end -->'
NAMES = (
    'comunicacao-clara', 'revisao-guiada-codigo', 'entender-alteracao',
    'decisao-tecnica-acompanhada', 'investigacao-erros', 'aprender-com-projeto',
    'ideia-em-tarefa', 'retomar-trabalho',
)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--codex-home', type=Path,
                        default=Path(os.environ.get('CODEX_HOME') or Path.home() / '.codex'))
    parser.add_argument('--skills-dir', type=Path, default=Path.home() / '.agents' / 'skills')
    args = parser.parse_args()
    root = Path(__file__).resolve().parent
    codex_dir = args.codex_home.expanduser().resolve()
    skills_dir = args.skills_dir.expanduser().resolve()
    agents = codex_dir / 'AGENTS.md'
    override = codex_dir / 'AGENTS.override.md'
    if override.exists() and override.read_text(encoding='utf-8-sig').strip():
        raise SystemExit('AGENTS.override.md está ativo. Integre as regras nele antes de instalar.')
    instructions = (root / 'config' / 'AGENTS.md').read_text(encoding='utf-8-sig').strip()
    sources = {}
    for name in NAMES:
        source = root / 'skills' / name / 'SKILL.md'
        content = source.read_text(encoding='utf-8-sig')
        if not content.startswith('---\n') or f'\nname: {name}\n' not in content:
            raise SystemExit(f'Skill inválida: {source}')
        sources[name] = source
    previous = agents.read_text(encoding='utf-8-sig') if agents.exists() else ''
    if previous.count(START) != previous.count(END) or previous.count(START) > 1:
        raise SystemExit('Bloco de instruções incompleto ou duplicado; revise AGENTS.md.')
    block = f'{START}\n{instructions}\n{END}'
    if START in previous:
        begin = previous.index(START)
        finish = previous.index(END)
        if finish < begin:
            raise SystemExit('Marcadores de instruções fora de ordem; revise AGENTS.md.')
        updated = previous[:begin] + block + previous[finish + len(END):]
    elif previous.strip() == instructions:
        updated = block + '\n'
    else:
        updated = (previous.rstrip() + '\n\n' if previous.strip() else '') + block + '\n'
    # Back up only files that will change. Never remove unrelated skills.
    changed = [(sources[n], skills_dir / n / 'SKILL.md') for n in NAMES
               if not (skills_dir / n / 'SKILL.md').exists()
               or sources[n].read_bytes() != (skills_dir / n / 'SKILL.md').read_bytes()]
    agents_changed = previous != updated
    backups = [dst for _, dst in changed if dst.exists()]
    if agents_changed and agents.exists():
        backups.append(agents)
    if backups:
        stamp = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')
        backup = codex_dir / 'backups' / 'codex-personal-skills' / stamp
        backup.mkdir(parents=True)
        for index, file in enumerate(backups):
            shutil.copy2(file, backup / f'{index}-{file.parent.name}-{file.name}')
        print(f'Cópia de segurança: {backup}')
    for source, target in changed:
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, target)
    if agents_changed:
        codex_dir.mkdir(parents=True, exist_ok=True)
        agents.write_text(updated, encoding='utf-8')
    print(f'8 skills disponíveis em: {skills_dir}')
    print(f'Instruções gerais: {agents}')
    print('Abra uma nova conversa no Codex para carregar as instruções.')


if __name__ == '__main__':
    main()
