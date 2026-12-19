"""Aggregate topic demand from a third-party learning catalogue (e.g. the IBM/Udemy Business xlsx) for internal topic research.
Writes only aggregate counts per topic (no course titles, no URLs). The catalogue is not republished. Usage: python3 -I scripts/catalog_topic_demand.py <catalogue.xlsx> [out.csv]"""
import csv, os, re, sys, collections
import openpyxl

KEYS = re.compile(r"adobe|snowflake|databricks|kafka|spark|airflow|dbt|bigquery|\bmcp\b|model context|agent|\bsql\b|data engineer|data analysis|business analytics|n8n|python|power bi|tableau|google analytics|aws|azure|kubernetes|docker|terraform", re.I)
MAP = {"sql": "academy/courses/advanced-sql-training.html", "snowflake": "academy/courses/snowflake-data-engineering-training.html", "kafka": "academy/courses/apache-kafka-training.html",
       "spark": "academy/courses/apache-spark-pyspark-training.html", "databricks": "academy/courses/databricks-lakehouse-training.html", "n8n": "academy/courses/n8n-ai-workflow-automation-training.html",
       "agent": "academy/courses/agentic-ai-training.html", "mcp": "academy/courses/agentic-ai-training.html", "model context": "academy/courses/agentic-ai-training.html"}


def main(src, out):
    ws = openpyxl.load_workbook(src, read_only=True).worksheets[0]
    rows = list(ws.iter_rows(values_only=True))
    head = [str(h or "").replace("\n", " ").strip() for h in rows[0]]
    ix = {h: i for i, h in enumerate(head)}
    agg = collections.defaultdict(lambda: [0, 0.0, 0])
    for r in rows[1:]:
        topic = str(r[ix["Course topic"]] or "").strip()
        if not topic or not KEYS.search(topic):
            continue
        a = agg[(r[ix["Category"]], topic)]
        a[0] += 1
        rt = r[ix["Avg Rating"]]
        if isinstance(rt, (int, float)):
            a[1] += rt
            a[2] += 1
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["category", "topic", "catalogue_courses", "mean_rating", "our_page"])
        for (cat, topic), (n, tot, k) in sorted(agg.items(), key=lambda x: -x[1][0]):
            page = next((v for key, v in MAP.items() if key in topic.lower()), "")
            w.writerow([cat, topic, n, round(tot / k, 2) if k else "", page])
    print(len(agg), "topics ->", out)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "seo", "catalog_topic_demand.csv"))
