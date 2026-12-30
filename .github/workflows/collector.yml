
name: ANIMIND Autonomous Data Collector

on:
  workflow_dispatch:

jobs:
  collect:
    runs-on: ubuntu-latest
    timeout-minutes: 10

    steps:
      - name: Checkout project
        uses: actions/checkout@v4

      - name: Setup Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.11"

      - name: Collect cat data
        run: python collector.py

      - name: Audit catalog
        run: python audit_catalog.py

      - name: Upload research files
        uses: actions/upload-artifact@v4
        with:
          name: animind-research-catalog
          path: data/
          if-no-files-found: warn
          retention-days: 30
