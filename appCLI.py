import click

@click.group()
def cli():
    """Simple Calculator CLI"""
    pass

@cli.command()
@click.argument('x', type=float)
@click.argument('y', type=float)
def add(x, y):
    """Add two numbers"""
    click.echo(f"{x} + {y} = {x + y}")

@cli.command()
@click.argument('x', type=float)
@click.argument('y', type=float)
def subtract(x, y):
    """Subtract two numbers"""
    click.echo(f"{x} - {y} = {x - y}")

@cli.command()
@click.argument('x', type=float)
@click.argument('y', type=float)
def multiply(x, y):
    """Multiply two numbers"""
    click.echo(f"{x} * {y} = {x * y}")

@cli.command()
@click.argument('x', type=float)
@click.argument('y', type=float)
def divide(x, y):
    """Divide two numbers"""
    if y == 0:
        click.echo("Error: Cannot divide by zero")
        return
    click.echo(f"{x} / {y} = {x / y}")

if __name__ == '__main__':
    cli()