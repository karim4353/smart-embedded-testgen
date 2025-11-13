import click
from backend import nlp_parser, test_generator, test_verifier, exporter

@click.group()
def cli():
    pass

@cli.command()
@click.option('--spec', required=True)
def generate(spec):
    entities = nlp_parser.parse_spec(spec)
    tests = test_generator.generate_tests(entities)
    click.echo('Generated %d tests' % len(tests))
    # save to out/
    exporter.export_tests_to_excel(tests, 'out/generated_tests.xlsx')

@cli.command()
@click.option('--input', 'input_path', required=True)
def simulate(input_path):
    # load tests from excel (very simple)
    from openpyxl import load_workbook
    wb = load_workbook(input_path)
    ws = wb.active
    tests = []
    for i,row in enumerate(ws.iter_rows(values_only=True)):
        if i==0: continue
        tests.append({'id': row[0], 'requirement_id': row[1], 'given': row[2], 'when': row[3], 'then': row[4], 'criticality': row[5]})
    results = test_verifier.run_tests(tests)
    click.echo(results)

@cli.command()
@click.option('--input', 'input_path', required=True)
@click.option('--out', 'out_path', default='out/exported_tests.xlsx')
def export(input_path, out_path):
    # passthrough
    from openpyxl import load_workbook
    wb = load_workbook(input_path)
    wb.save(out_path)
    click.echo('Exported to %s' % out_path)

if __name__ == '__main__':
    cli()
