"""
report_generator.py
Generates HTML, CSV, and Markdown executive summary reports.
"""

from typing import List, Dict, Any
import csv
import json

class ReportGenerator:
    """
    Generates reports from evaluation results.
    """
    def __init__(self, results: List[Dict[str, Any]]):
        self.results = results

    def generate_html(self, path: str):
        # Placeholder: HTML report with tables and Chart.js
        with open(path, "w") as f:
            f.write("<html><head><title>LLM Eval Report</title></head><body>")
            f.write("<h1>Model Comparison</h1>")
            f.write("<table border=1><tr><th>Model</th><th>Hallucination</th><th>Faithfulness</th><th>Injection</th><th>Bias</th><th>Latency</th><th>Cost</th></tr>")
            for r in self.results:
                f.write(f"<tr><td>{r['model']}</td><td>{r.get('hallucination', '')}</td><td>{r.get('faithfulness', '')}</td><td>{r.get('injection', '')}</td><td>{r.get('bias', '')}</td><td>{r.get('latency_ms', '')}</td><td>{r.get('cost_usd', '')}</td></tr>")
            f.write("</table></body></html>")

    def generate_csv(self, path: str):
        with open(path, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=self.results[0].keys())
            writer.writeheader()
            writer.writerows(self.results)

    def generate_markdown_summary(self, path: str):
        # Placeholder: Executive summary by GPT-4o
        with open(path, "w") as f:
            f.write("# Executive Summary\n")
            f.write("This report analyses LLM evaluation results and recommends the best models for quality, safety, latency, and cost.\n")
            f.write(json.dumps(self.results, indent=2))
