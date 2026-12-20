"""Generates SAMPLE (made-up) SunGrid job data into jobs.db. Not real data."""
import sqlite3, random
from datetime import date, timedelta

random.seed(42)
first = ["Ali", "Ahmed", "Sara", "Fatima", "Usman", "Ayesha", "Bilal", "Hina", "Zain", "Maryam"]
last = ["Khan", "Malik", "Raza", "Sheikh", "Butt", "Qureshi", "Iqbal", "Chaudhry"]
areas = ["Gulberg", "DHA", "Satellite Town", "Bahria Town", "Model Town", "F-10"]
cities = ["Lahore", "Rawalpindi", "Islamabad", "Faisalabad"]

con = sqlite3.connect("jobs.db")
cur = con.cursor()
cur.execute("DROP TABLE IF EXISTS jobs")
cur.execute("""CREATE TABLE jobs (
    job_id INTEGER PRIMARY KEY,
    customer_name TEXT,
    site_address TEXT,
    panel_count INTEGER,
    inverter_serial TEXT,
    install_date TEXT)""")

for i in range(1, 201):
    name = f"{random.choice(first)} {random.choice(last)}"
    addr = f"House {random.randint(1, 500)}, {random.choice(areas)}, {random.choice(cities)}"
    panels = random.randint(4, 40)
    serial = f"INV-{random.randint(100000, 999999)}"
    d = date(2024, 1, 1) + timedelta(days=random.randint(0, 700))
    cur.execute("INSERT INTO jobs VALUES (?,?,?,?,?,?)",
                (i, name, addr, panels, serial, d.isoformat()))

con.commit()
print("Rows:", cur.execute("SELECT COUNT(*) FROM jobs").fetchone()[0])
con.close()
