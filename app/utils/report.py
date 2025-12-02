# app/utils/report.py
def generate_report(summary, qa_results):
    html = f"""
    <h1>Interview Analysis Report</h1>
    <h2>Summary</h2>
    <p>{summary}</p>
    <h2>Technical Breakdown</h2>

    {"".join([
        f"<h3>{i['question']}</h3>"
        f"<p><b>Candidate Answer:</b> {i['candidate_answer']}</p>"
        f"<p><b>Accuracy:</b> {i['accuracy_score']}</p>"
    for i in qa_results])}
    """

    with open("report.html", "w") as f:
        f.write(html)

    return "report.html"
