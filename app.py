import sqlite3
from datetime import datetime
from flask import Flask, render_template, request, redirect
app = Flask(__name__)
def get_db_connection():
    connection = sqlite3.connect("database.db")
    connection.row_factory = sqlite3.Row
    return connection
def init_db():
    connection = get_db_connection()
    connection.execute("""
        CREATE TABLE IF NOT EXISTS resources(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            type TEXT NOT NULL,
            region TEXT NOT NULL, 
            status TEXT NOT NULL
        )
    """)
    connection.commit()
    connection.close()

    {
        "name": "Web Server",
        "type": "EC2",
        "region": "us-east-1",
        "status": "Running"
    },
    {
        "name": "Database",
        "type": "RDS",
        "region": "us-east-1",
        "status": "Running"
    },
    {
        "name": "Storage",
        "type": "S3",
        "region": "us-east-1",
        "status": "Active"
    }
@app.route("/")
def home():
    search = request.args.get("search", "")
    resource_type = request.args.get("type", "")
    status = request.args.get("status", "")
    region = request.args.get("region", "")
    connection = get_db_connection()
    query = "SELECT * FROM resources WHERE 1=1"
    parameters = []
    if search:
        query += """
            AND (
                name LIKE ?
                OR type LIKE ?
                OR region LIKE ?
                OR status LIKE ?
            )
        """
        search_value = "%" + search + "%"
        parameters.extend([
            search_value,
            search_value,
            search_value,
            search_value
        ])
    if resource_type:
        query += " AND type = ?"
        parameters.append(resource_type)
    if status:
        query += " AND status = ?"
        parameters.append(status)
    if region:
        query += " AND region = ?"
        parameters.append(region)
    # Get the resources
    resources = connection.execute(
        query,
        parameters
    ).fetchall()
    regions = connection.execute(
    "SELECT DISTINCT region FROM resources ORDER BY region"
    ).fetchall()
    total_resources = len(resources)
    running_resources = sum(
    1 for resource in resources
    if resource["status"] == "Running"
    )
    stopped_resources = sum(
    1 for resource in resources
    if resource["status"] == "Stopped"
    )
    active_resources = sum(
    1 for resource in resources
    if resource["status"] == "Active"
    )
    ec2_resources = sum(
        1 for resource in resources
        if resource["type"] == "EC2"
        )
    s3_resources = sum(
        1 for resource in resources
        if resource["type"] == "S3"
        )
    rds_resources = sum(
        1 for resource in resources
        if resource["type"] == "RDS"
        )
    connection.close()
    last_updated = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return render_template(
        "index.html",
        resources=resources,
        total_resources=total_resources,
        running_resources=running_resources,
        stopped_resources=stopped_resources,
        active_resources=active_resources,
        ec2_resources=ec2_resources,
        s3_resources=s3_resources,
        rds_resources=rds_resources,
        search=search,
        resource_type=resource_type,
        status=status,
        region=region,
        regions=regions,
        last_updated=last_updated
    )
@app.route("/add", methods=["GET", "POST"])
def add_resource():
    if request.method == "POST":
        name = request.form["name"]
        resource_type = request.form["type"]
        region = request.form["region"]
        status = request.form["status"]
        connection = get_db_connection()
        connection.execute(
            """
            INSERT INTO resources (name, type, region, status)
            VALUES(?, ?, ?, ?)
            """,
            (name, resource_type, region, status)
        )
        connection.commit()
        connection.close()
        return redirect("/")
    return render_template("add_resource.html")
@app.route("/delete/<int:index>")
def delete_resource(index):
    connection = get_db_connection()
    connection.execute(
         "DELETE FROM resources WHERE id = ?",
         (index,)
    )
    connection.commit()
    connection.close()
    return redirect("/")
@app.route("/edit/<int:index>", methods=["GET", "POST"])
def edit_resource(index):
        connection = get_db_connection()
        resource = connection.execute(
             "SELECT * FROM resources WHERE id = ?",
             (index,)
        ).fetchone()
        if request.method == "POST":
             name = request.form["name"]
             resource_type = request.form["type"]
             region = request.form["region"]
             status = request.form["status"]
             connection.execute(
                  """
                  UPDATE resources
                  SET name = ?, type = ?, region = ?, status=?
                  WHERE id = ?
                  """,
                  (name, resource_type, region, status, index)
             )
             connection.commit()
             connection.close()
             return redirect("/")
        connection.close()
        return render_template("edit_resource.html", resource=resource)
if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5000, debug=True)