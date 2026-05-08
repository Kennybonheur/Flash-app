from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from config import get_db

app = Flask(__name__)
app.secret_key = "social_db_secret_2024"


# ─────────────────────────────────────────
#  HOME
# ─────────────────────────────────────────
@app.route('/')
def home():
    try:
        conn = get_db()
        cursor = conn.cursor()

        cursor.execute("SELECT COUNT(*) FROM users")
        user_count = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM profiles")
        profile_count = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM posts")
        post_count = cursor.fetchone()[0]

        cursor.execute("SELECT SUM(likes) FROM posts")
        total_likes = cursor.fetchone()[0] or 0

        conn.close()
        return render_template('index.html',
                               user_count=user_count,
                               profile_count=profile_count,
                               post_count=post_count,
                               total_likes=total_likes)
    except Exception as e:
        flash(f"Database connection error: {e}", "error")
        return render_template('index.html',
                               user_count=0, profile_count=0,
                               post_count=0, total_likes=0)


# ─────────────────────────────────────────
#  USERS
# ─────────────────────────────────────────
@app.route('/users')
def users():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT id, name FROM users ORDER BY id DESC")
    rows = cursor.fetchall()
    conn.close()
    return render_template('users.html', users=rows)


@app.route('/users/add', methods=['POST'])
def add_user():
    name = request.form.get('name', '').strip()
    if not name:
        flash("Name cannot be empty.", "error")
        return redirect(url_for('users'))
    try:
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO users (name) VALUES (%s)", (name,))
        conn.commit()
        conn.close()
        flash(f"User '{name}' added successfully!", "success")
    except Exception as e:
        flash(f"Error adding user: {e}", "error")
    return redirect(url_for('users'))


@app.route('/users/update/<int:user_id>', methods=['POST'])
def update_user(user_id):
    name = request.form.get('name', '').strip()
    if not name:
        flash("Name cannot be empty.", "error")
        return redirect(url_for('users'))
    try:
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute("UPDATE users SET name=%s WHERE id=%s", (name, user_id))
        conn.commit()
        conn.close()
        flash(f"User updated successfully!", "success")
    except Exception as e:
        flash(f"Error updating user: {e}", "error")
    return redirect(url_for('users'))


@app.route('/users/delete/<int:user_id>')
def delete_user(user_id):
    try:
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM users WHERE id=%s", (user_id,))
        conn.commit()
        conn.close()
        flash("User deleted (profiles & posts removed too).", "success")
    except Exception as e:
        flash(f"Error deleting user: {e}", "error")
    return redirect(url_for('users'))


# ─────────────────────────────────────────
#  PROFILES
# ─────────────────────────────────────────
@app.route('/profiles')
def profiles():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT p.user_id, u.name, p.age, p.city
        FROM profiles p
        JOIN users u ON p.user_id = u.id
        ORDER BY p.user_id DESC
    """)
    rows = cursor.fetchall()

    cursor.execute("SELECT id, name FROM users ORDER BY name")
    all_users = cursor.fetchall()
    conn.close()
    return render_template('profiles.html', profiles=rows, all_users=all_users)


@app.route('/profiles/add', methods=['POST'])
def add_profile():
    try:
        user_id = int(request.form['user_id'])
        age = int(request.form['age'])
        city = request.form.get('city', '').strip()
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO profiles (user_id, age, city) VALUES (%s, %s, %s)",
            (user_id, age, city)
        )
        conn.commit()
        conn.close()
        flash("Profile added successfully!", "success")
    except Exception as e:
        flash(f"Error: {e}", "error")
    return redirect(url_for('profiles'))


@app.route('/profiles/delete/<int:user_id>')
def delete_profile(user_id):
    try:
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM profiles WHERE user_id=%s", (user_id,))
        conn.commit()
        conn.close()
        flash("Profile deleted.", "success")
    except Exception as e:
        flash(f"Error: {e}", "error")
    return redirect(url_for('profiles'))


# ─────────────────────────────────────────
#  POSTS
# ─────────────────────────────────────────
@app.route('/posts')
def posts():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT po.id, u.name, po.text, po.likes, po.user_id
        FROM posts po
        JOIN users u ON po.user_id = u.id
        ORDER BY po.id DESC
    """)
    rows = cursor.fetchall()

    cursor.execute("SELECT id, name FROM users ORDER BY name")
    all_users = cursor.fetchall()
    conn.close()
    return render_template('posts.html', posts=rows, all_users=all_users)


@app.route('/posts/add', methods=['POST'])
def add_post():
    try:
        user_id = int(request.form['user_id'])
        text = request.form.get('text', '').strip()
        likes = int(request.form.get('likes', 0))
        if not text:
            flash("Post text cannot be empty.", "error")
            return redirect(url_for('posts'))
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO posts (user_id, text, likes) VALUES (%s, %s, %s)",
            (user_id, text, likes)
        )
        conn.commit()
        conn.close()
        flash("Post published!", "success")
    except Exception as e:
        flash(f"Error: {e}", "error")
    return redirect(url_for('posts'))


@app.route('/posts/delete/<int:post_id>')
def delete_post(post_id):
    try:
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM posts WHERE id=%s", (post_id,))
        conn.commit()
        conn.close()
        flash("Post deleted.", "success")
    except Exception as e:
        flash(f"Error: {e}", "error")
    return redirect(url_for('posts'))


# ─────────────────────────────────────────
#  JOINED VIEW
# ─────────────────────────────────────────
@app.route('/joined')
def joined():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT u.id, u.name, p.age, p.city, po.text, po.likes
        FROM users u
        LEFT JOIN profiles p ON u.id = p.user_id
        LEFT JOIN posts po ON u.id = po.user_id
        ORDER BY u.id, po.id
    """)
    rows = cursor.fetchall()
    conn.close()
    return render_template('joined.html', rows=rows)


# ─────────────────────────────────────────
#  RUN
# ─────────────────────────────────────────
if __name__ == '__main__':
    app.run(debug=True)
