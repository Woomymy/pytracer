# Installs pytracer
install:
    pip install .

# Runs unit tests
test:
    coverage run -m pytest

# Outputs code coverage HTML
covhtml:
    coverage html

