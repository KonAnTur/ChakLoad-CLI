"""Printers for configuration-related output."""
import typer


def print_config(cfg):
    """Print the current configuration state."""
    typer.echo("Current config:")
    typer.echo(f"  Framework: {cfg.framework}")
    typer.echo(f"  Test Type: {cfg.test_type}")
    typer.echo(f"  URL: {cfg.target_url}")
    typer.echo(f"  Users: {cfg.users}")
    typer.echo(f"  Duration: {cfg.duration}s")
    typer.echo(f"  Ramp-up: {cfg.rampup}s")


def print_saved_configs(names):
    """Print the list of saved configuration presets."""
    if not names:
        typer.echo("No saved configs. Use /config save <name>.")
        return
    typer.echo("Saved configs:")
    for n in names:
        typer.echo(f"  - {n}")
