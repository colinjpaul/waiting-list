"""Layer 4 fixtures (W1).

The browser tests need the app running on http://127.0.0.1:8050 (base_url in
pytest.ini). For now, start it yourself in a second terminal:
    python app.py
W1 replaces that with a session fixture that starts it for you.
"""
import pytest


@pytest.fixture(scope="session")
def app_server():
    """W1: start app.py in the background, wait until :8050 answers, stop it after.

    Hints:
    - subprocess.Popen([sys.executable, "app.py"]) starts it.
    - Loop for a few seconds trying urllib.request.urlopen("http://127.0.0.1:8050").
    - yield, then proc.terminate() after.
    """
    pytest.skip("W1: app_server fixture not written yet (start python app.py by hand for now)")
