from getpass import getpass
from app import app, db, User
from werkzeug.security import generate_password_hash
with app.app_context():
    db.create_all()
    username = input("Логін [admin]: ").strip() or "admin"
    full_name = input("ПІБ адміністратора: ").strip() or "Адміністратор системи"
    password = getpass("Пароль (мінімум 12 символів): ")
    if len(password) < 12: raise SystemExit("Пароль має містити не менше 12 символів.")
    if User.query.filter_by(username=username).first(): raise SystemExit("Логін уже зайнятий.")
    db.session.add(User(username=username, full_name=full_name,
                        password_hash=generate_password_hash(password), role="admin"))
    db.session.commit()
    print("Адміністратора створено.")
