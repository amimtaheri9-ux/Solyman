
name: ANIMIND Autonomous Data Collector

on:
  workflow_dispatch:
  schedule:
    - cron: "0 8 * * *"
  push:
    branches:
      - main

permissions:
  contents: read

jobs:
  collect:
    runs-on: ubuntu-latest

    steps:
      - name: Get project files
        uses: actions/checkout@v4

      - name: Setup Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.11"

      - name: Run data collector
        run: python collector.py

      - name: Audit collected data
        run: python audit_catalog.py

      - name: Save collected catalog and report
        uses: actions/upload-artifact@v4
        with:
          name: animind-research-catalog
          path: |
            data/catalog.json
            data/audit_report.json
          if-no-files-found: error
          retention-days: 30
