"""Execute this plain-Python notebook without opening a Jupyter server.

Stores real stdout and generated Matplotlib displays in the notebook. Use
--html to also create an offline HTML export. Errors stop execution immediately.
"""
from pathlib import Path
from io import BytesIO, StringIO
from contextlib import redirect_stdout, redirect_stderr
import argparse
import base64
import os
import nbformat
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--html', action='store_true', help='also export offline HTML')
    args = parser.parse_args()
    root = Path(__file__).resolve().parent
    os.chdir(root)
    path = root / 'project_reproduction.ipynb'
    notebook = nbformat.read(path, as_version=4)
    nbformat.validate(notebook)
    namespace = {'__name__': '__main__'}
    for count, cell in enumerate((c for c in notebook.cells if c.cell_type == 'code'), 1):
        cell.outputs = []
        stdout, stderr = StringIO(), StringIO()
        def flush_streams():
            for stream, name in ((stdout, 'stdout'), (stderr, 'stderr')):
                value = stream.getvalue()
                if value:
                    cell.outputs.append(nbformat.v4.new_output('stream', name=name, text=value))
                    stream.seek(0); stream.truncate(0)
        def show(*args, **kwargs):
            flush_streams()
            for number in plt.get_fignums():
                image = BytesIO()
                plt.figure(number).savefig(image, format='png', dpi=100, bbox_inches='tight')
                cell.outputs.append(nbformat.v4.new_output('display_data', data={
                    'image/png': base64.b64encode(image.getvalue()).decode('ascii'),
                    'text/plain': '<Matplotlib figure generated during notebook execution>'}))
        plt.show = show
        print(f'Running code cell {count}...', flush=True)
        with redirect_stdout(stdout), redirect_stderr(stderr):
            exec(compile(cell.source, f'{path.name}:cell-{count}', 'exec'), namespace)
        flush_streams()
        cell.execution_count = count
        for output in cell.outputs:
            if output.output_type == 'stream' and output.name == 'stdout':
                print(output.text, end='')
    nbformat.validate(notebook)
    nbformat.write(notebook, path)
    if args.html:
        from nbconvert import HTMLExporter
        exporter = HTMLExporter(template_name='lab')
        html, _ = exporter.from_notebook_node(notebook)
        (root / 'project_reproduction.html').write_text(html, encoding='utf-8')
    print(f'Completed {count} code cells; notebook outputs saved.')


if __name__ == '__main__':
    main()
