"""Open the project's browser-based sorting visualizer."""

from pathlib import Path
import webbrowser


def main():
    visualizer = Path(__file__).resolve().with_name("Sorting Lab.html")
    if not visualizer.is_file():
        raise FileNotFoundError(
            f"Could not find {visualizer.name}. Keep it in the project root."
        )
    opened = webbrowser.open(visualizer.as_uri())
    if not opened:
        print(f"Open this file in your browser: {visualizer}")
    else:
        print("Sorting Lab visualizer opened in your default browser.")


if __name__ == "__main__":
    main()
