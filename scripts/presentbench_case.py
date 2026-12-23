"""Route exactly one local case to PresentBench. Default is offline validation."""
import argparse
import sys
import shutil
from pathlib import Path


def inspect(data, case):
    root = data.resolve()
    item = (root / case).resolve()
    rel = item.relative_to(root)
    if len(rel.parts) != 3:
        raise ValueError('Use domain/source/case relative to data root')
    domain = rel.parts[0]
    task = item / 'generation_task'
    required = [task/'instructions.md', task/'judge_prompt.json',
                root/domain/'judge_weights.yaml', root/domain/'common_judge_prompt.json']
    materials = sorted(p for p in item.glob('material*') if p.is_file()
                       and p.suffix.lower() in ('.md','.pdf'))
    if not materials or not all(p.is_file() for p in required):
        raise ValueError('Missing material, instructions or judge files. Check revision.')
    return item, domain, materials+[required[0]]


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('data','out'):
        p.add_argument('--'+name,type=Path,required=True)
    p.add_argument('--case',required=True)
    p.add_argument('--export-input',action='store_true')
    p.add_argument('--upstream',type=Path)
    p.add_argument('--model')
    p.add_argument('--evaluate',action='store_true',help='Calls a paid external API')
    a=p.parse_args()
    root=a.data.resolve()
    item,domain,inputs=inspect(root,a.case)
    out=a.out.resolve()
    if a.export_input and a.evaluate:
        p.error('Separate generation and evaluation')
    if a.export_input:
        out.mkdir(parents=True,exist_ok=False)
        for src in inputs:
            shutil.copyfile(src,out/src.name)
        print('Only source documents and instructions copied:',len(inputs))
        return
    pdf=out/item.relative_to(root)/'generation_task'/'results'/'slides.pdf'
    if not pdf.is_file() or not pdf.stat().st_size:
        raise FileNotFoundError(pdf)
    print('Found inputs and PDF:',pdf)
    if not a.evaluate:
        return
    if not a.upstream or not a.model:
        p.error('--evaluate requires --upstream and --model')
    if not (a.upstream/'judge_all.py').is_file():
        raise FileNotFoundError('Missing upstream judge_all.py')
    sys.path.insert(0,str(a.upstream.resolve()))
    from judge_all import run_once
    _,_,error=run_once(api_type='gemini',model=a.model,thinking_level=None,
                       type_name=domain,data_item_dir=item,result_root=out,
                       data_root=root,retry=1,repeats=1)
    if error:
        raise RuntimeError(str(error))


if __name__=='__main__':
    main()
