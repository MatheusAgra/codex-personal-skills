#!/usr/bin/env python3
"""Restaura a cópia preservada em um destino vazio, sem usar a rede."""
import argparse
from pathlib import Path
import shutil


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--output', required=True, type=Path)
    args = ap.parse_args()
    src = Path(__file__).resolve().parents[1] / 'assets' / 'upstream'
    dst = args.output.expanduser().resolve()
    if dst == src or src in dst.parents or dst in src.parents:
        ap.error('Escolha um destino fora da cópia preservada.')
    if dst.exists() and (not dst.is_dir() or any(dst.iterdir())):
        ap.error('O destino precisa ser uma pasta vazia ou ainda inexistente.')
    shutil.copytree(src, dst, dirs_exist_ok=True)
    print('Projeto restaurado em:', dst)
    print('Site pronto em:', dst / 'docs')


if __name__ == '__main__':
    main()
