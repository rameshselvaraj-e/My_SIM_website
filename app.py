from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
import mysql.connector
from mysql.connector import Error
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'server_inventory_secret_key_2024'

# ─── Database Configuration ───────────────────────────────────────────────────
DB_CONFIG = {
    'host': 'localhost',
    'user': 'ramesh',
    'password': 'Admin@123',  # Change this
    'database': 'server_inventory'
}

def get_db_connection():
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        return conn
    except Error as e:
        print(f"Database connection error: {e}")
        return None

# ─── Routes ───────────────────────────────────────────────────────────────────

@app.route('/')
def index():
    conn = get_db_connection()
    servers = []
    stats = {'total': 0, 'online': 0, 'offline': 0, 'maintenance': 0}
    if conn:
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM servers ORDER BY created_at DESC")
        servers = cursor.fetchall()
        stats['total'] = len(servers)
        stats['online'] = sum(1 for s in servers if s['status'] == 'Online')
        stats['offline'] = sum(1 for s in servers if s['status'] == 'Offline')
        stats['maintenance'] = sum(1 for s in servers if s['status'] == 'Maintenance')
        cursor.close()
        conn.close()
    return render_template('index.html', servers=servers, stats=stats)

@app.route('/add', methods=['GET', 'POST'])
def add_server():
    if request.method == 'POST':
        data = {
            'name': request.form['name'],
            'ip_address': request.form['ip_address'],
            'os': request.form['os'],
            'cpu_cores': request.form['cpu_cores'],
            'ram_gb': request.form['ram_gb'],
            'storage_tb': request.form['storage_tb'],
            'location': request.form['location'],
            'status': request.form['status'],
            'owner': request.form['owner'],
            'notes': request.form.get('notes', '')
        }
        conn = get_db_connection()
        if conn:
            cursor = conn.cursor()
            sql = """INSERT INTO servers (name, ip_address, os, cpu_cores, ram_gb, storage_tb, location, status, owner, notes)
                     VALUES (%(name)s, %(ip_address)s, %(os)s, %(cpu_cores)s, %(ram_gb)s, %(storage_tb)s, %(location)s, %(status)s, %(owner)s, %(notes)s)"""
            cursor.execute(sql, data)
            conn.commit()
            cursor.close()
            conn.close()
            flash('Server added successfully!', 'success')
            return redirect(url_for('index'))
        flash('Database connection failed!', 'error')
    return render_template('add_server.html')

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_server(id):
    conn = get_db_connection()
    if not conn:
        flash('Database connection failed!', 'error')
        return redirect(url_for('index'))
    cursor = conn.cursor(dictionary=True)
    if request.method == 'POST':
        data = {
            'id': id,
            'name': request.form['name'],
            'ip_address': request.form['ip_address'],
            'os': request.form['os'],
            'cpu_cores': request.form['cpu_cores'],
            'ram_gb': request.form['ram_gb'],
            'storage_tb': request.form['storage_tb'],
            'location': request.form['location'],
            'status': request.form['status'],
            'owner': request.form['owner'],
            'notes': request.form.get('notes', '')
        }
        sql = """UPDATE servers SET name=%(name)s, ip_address=%(ip_address)s, os=%(os)s,
                 cpu_cores=%(cpu_cores)s, ram_gb=%(ram_gb)s, storage_tb=%(storage_tb)s,
                 location=%(location)s, status=%(status)s, owner=%(owner)s, notes=%(notes)s
                 WHERE id=%(id)s"""
        cursor.execute(sql, data)
        conn.commit()
        cursor.close()
        conn.close()
        flash('Server updated successfully!', 'success')
        return redirect(url_for('index'))
    cursor.execute("SELECT * FROM servers WHERE id = %s", (id,))
    server = cursor.fetchone()
    cursor.close()
    conn.close()
    if not server:
        flash('Server not found!', 'error')
        return redirect(url_for('index'))
    return render_template('edit_server.html', server=server)

@app.route('/delete/<int:id>', methods=['POST'])
def delete_server(id):
    conn = get_db_connection()
    if conn:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM servers WHERE id = %s", (id,))
        conn.commit()
        cursor.close()
        conn.close()
        flash('Server deleted successfully!', 'success')
    else:
        flash('Database connection failed!', 'error')
    return redirect(url_for('index'))

@app.route('/view/<int:id>')
def view_server(id):
    conn = get_db_connection()
    if not conn:
        flash('Database connection failed!', 'error')
        return redirect(url_for('index'))
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM servers WHERE id = %s", (id,))
    server = cursor.fetchone()
    cursor.close()
    conn.close()
    if not server:
        flash('Server not found!', 'error')
        return redirect(url_for('index'))
    return render_template('view_server.html', server=server)

@app.route('/search')
def search():
    query = request.args.get('q', '')
    conn = get_db_connection()
    servers = []
    if conn and query:
        cursor = conn.cursor(dictionary=True)
        sql = """SELECT * FROM servers WHERE name LIKE %s OR ip_address LIKE %s 
                 OR os LIKE %s OR location LIKE %s OR owner LIKE %s"""
        like = f'%{query}%'
        cursor.execute(sql, (like, like, like, like, like))
        servers = cursor.fetchall()
        cursor.close()
        conn.close()
    return render_template('search_results.html', servers=servers, query=query)

if __name__ == '__main__':
    app.run(debug=True, host='192.168.73.128', port=8181)

