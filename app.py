import csv, io, os
from datetime import date, datetime
from functools import wraps
from dotenv import load_dotenv
from flask import Flask, abort, flash, make_response, redirect, render_template, request, url_for
from flask_login import LoginManager, UserMixin, current_user, login_required, login_user, logout_user
from flask_sqlalchemy import SQLAlchemy
from flask_wtf import CSRFProtect
from werkzeug.security import check_password_hash, generate_password_hash

load_dotenv()
app = Flask(__name__)
app.config.update(
    SECRET_KEY=os.getenv("SECRET_KEY", "change-this-secret-before-deployment"),
    SQLALCHEMY_DATABASE_URI=os.getenv("DATABASE_URL", "postgresql+psycopg://oblik:oblik_password@localhost:5432/ias_oblik"),
    SQLALCHEMY_TRACK_MODIFICATIONS=False,
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE="Lax",
)
db = SQLAlchemy(app)
CSRFProtect(app)
login_manager = LoginManager(app)
login_manager.login_view = "login"
login_manager.login_message = "Для доступу необхідно увійти в систему."

class User(UserMixin, db.Model):
    __tablename__ = "users"
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    full_name = db.Column(db.String(160), nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), nullable=False, default="operator")
    is_active_user = db.Column(db.Boolean, nullable=False, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    @property
    def is_active(self): return self.is_active_user
    def get_id(self): return str(self.id)

class Document(db.Model):
    __tablename__ = "documents"
    id = db.Column(db.Integer, primary_key=True)
    reg_number = db.Column(db.String(60), unique=True, nullable=False, index=True)
    title = db.Column(db.String(250), nullable=False)
    doc_type = db.Column(db.String(80), nullable=False)
    received_date = db.Column(db.Date, nullable=False, default=date.today)
    sender = db.Column(db.String(180), nullable=False)
    executor_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"))
    summary = db.Column(db.Text, nullable=False)
    due_date = db.Column(db.Date)
    status = db.Column(db.String(30), nullable=False, default="На опрацюванні")
    priority = db.Column(db.String(20), nullable=False, default="Звичайний")
    created_by = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    executor = db.relationship("User", foreign_keys=[executor_id])
    author = db.relationship("User", foreign_keys=[created_by])

class AuditLog(db.Model):
    __tablename__ = "audit_logs"
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"))
    action = db.Column(db.String(80), nullable=False)
    entity = db.Column(db.String(80), nullable=False)
    entity_id = db.Column(db.Integer)
    details = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    user = db.relationship("User")

@login_manager.user_loader
def load_user(uid): return db.session.get(User, int(uid))

def roles_required(*roles):
    def deco(fn):
        @wraps(fn)
        def wrapped(*a, **kw):
            if not current_user.is_authenticated: return login_manager.unauthorized()
            if current_user.role not in roles: abort(403)
            return fn(*a, **kw)
        return wrapped
    return deco

def log_action(action, entity, entity_id=None, details=None):
    db.session.add(AuditLog(user_id=current_user.id if current_user.is_authenticated else None,
                            action=action, entity=entity, entity_id=entity_id, details=details))

@app.context_processor
def globals_for_templates(): return {"today": date.today()}

@app.route("/")
@login_required
def dashboard():
    total = Document.query.count()
    completed = Document.query.filter_by(status="Виконано").count()
    active = Document.query.filter_by(status="На опрацюванні").count()
    overdue = Document.query.filter(Document.due_date < date.today(), Document.due_date.isnot(None),
                                    Document.status != "Виконано").count()
    recent = Document.query.order_by(Document.created_at.desc()).limit(8).all()
    statuses = db.session.query(Document.status, db.func.count(Document.id)).group_by(Document.status).all()
    types = db.session.query(Document.doc_type, db.func.count(Document.id)).group_by(Document.doc_type).all()
    return render_template("dashboard.html", total=total, completed=completed, active=active,
                           overdue=overdue, recent=recent, statuses=statuses, types=types)

@app.route("/documents")
@login_required
def documents():
    q = Document.query
    term = request.args.get("q", "").strip()
    if term:
        like = f"%{term}%"
        q = q.filter(db.or_(Document.reg_number.ilike(like), Document.title.ilike(like),
                            Document.sender.ilike(like), Document.summary.ilike(like)))
    for key, field in [("status", Document.status), ("type", Document.doc_type)]:
        if request.args.get(key): q = q.filter(field == request.args[key])
    if request.args.get("executor", "").isdigit():
        q = q.filter(Document.executor_id == int(request.args["executor"]))
    for key, op in [("date_from", ">="), ("date_to", "<=")]:
        value = request.args.get(key)
        if value:
            try:
                dt = date.fromisoformat(value)
                q = q.filter(Document.received_date >= dt if op == ">=" else Document.received_date <= dt)
            except ValueError: flash("Некоректний формат дати фільтра.", "warning")
    docs = q.order_by(Document.received_date.desc(), Document.id.desc()).all()
    users = User.query.filter_by(is_active_user=True).order_by(User.full_name).all()
    types = [x[0] for x in db.session.query(Document.doc_type).distinct().order_by(Document.doc_type)]
    return render_template("documents.html", documents=docs, users=users, types=types, filters=request.args)

def document_form_data(doc=None):
    users = User.query.filter_by(is_active_user=True).order_by(User.full_name).all()
    if request.method == "GET": return render_template("document_form.html", doc=doc, users=users)
    f = request.form
    reg = f["reg_number"].strip()
    duplicate = Document.query.filter(Document.reg_number == reg)
    if doc: duplicate = duplicate.filter(Document.id != doc.id)
    if duplicate.first():
        flash("Документ із таким реєстраційним номером уже існує.", "danger")
        return render_template("document_form.html", doc=doc, users=users)
    values = dict(reg_number=reg, title=f["title"].strip(), doc_type=f["doc_type"],
                  received_date=date.fromisoformat(f["received_date"]), sender=f["sender"].strip(),
                  executor_id=int(f["executor_id"]) if f.get("executor_id") else None,
                  summary=f["summary"].strip(), due_date=date.fromisoformat(f["due_date"]) if f.get("due_date") else None,
                  status=f["status"], priority=f["priority"])
    if doc:
        for k, v in values.items(): setattr(doc, k, v)
        log_action("Редагування", "Документ", doc.id, doc.reg_number)
    else:
        doc = Document(**values, created_by=current_user.id)
        db.session.add(doc)
        db.session.flush()
        log_action("Реєстрація", "Документ", doc.id, doc.reg_number)
    db.session.commit()
    flash("Дані документа збережено.", "success")
    return redirect(url_for("document_detail", doc_id=doc.id))

@app.route("/documents/new", methods=["GET", "POST"])
@login_required
@roles_required("admin", "operator")
def document_new(): return document_form_data()

@app.route("/documents/<int:doc_id>")
@login_required
def document_detail(doc_id): return render_template("document_detail.html", doc=db.get_or_404(Document, doc_id))

@app.route("/documents/<int:doc_id>/edit", methods=["GET", "POST"])
@login_required
@roles_required("admin", "operator")
def document_edit(doc_id): return document_form_data(db.get_or_404(Document, doc_id))

@app.route("/documents/<int:doc_id>/delete", methods=["POST"])
@login_required
@roles_required("admin")
def document_delete(doc_id):
    doc = db.get_or_404(Document, doc_id)
    log_action("Видалення", "Документ", doc.id, doc.reg_number)
    db.session.delete(doc); db.session.commit()
    flash("Документ видалено.", "success")
    return redirect(url_for("documents"))

@app.route("/reports/export.csv")
@login_required
def export_csv():
    output = io.StringIO()
    w = csv.writer(output, delimiter=";")
    w.writerow(["Реєстраційний номер","Назва","Тип","Дата надходження","Відправник","Виконавець","Строк","Статус","Пріоритет","Зміст"])
    docs = Document.query.order_by(Document.received_date.desc()).all()
    for d in docs:
        w.writerow([d.reg_number,d.title,d.doc_type,d.received_date,d.sender,
                    d.executor.full_name if d.executor else "",d.due_date or "",d.status,d.priority,d.summary])
    response = make_response("\\ufeff" + output.getvalue())
    response.headers["Content-Type"] = "text/csv; charset=utf-8"
    response.headers["Content-Disposition"] = "attachment; filename=ias_oblik_documents.csv"
    log_action("Експорт CSV", "Звіт", details=f"Записів: {len(docs)}"); db.session.commit()
    return response

@app.route("/users", methods=["GET", "POST"])
@login_required
@roles_required("admin")
def users():
    if request.method == "POST":
        username = request.form["username"].strip()
        if User.query.filter_by(username=username).first(): flash("Такий логін уже існує.", "danger")
        else:
            u = User(username=username, full_name=request.form["full_name"].strip(),
                     password_hash=generate_password_hash(request.form["password"]), role=request.form["role"])
            db.session.add(u); db.session.flush(); log_action("Створення користувача","Користувач",u.id,username)
            db.session.commit(); flash("Користувача створено.", "success")
        return redirect(url_for("users"))
    return render_template("users.html", users=User.query.order_by(User.full_name).all())

@app.route("/audit")
@login_required
@roles_required("admin")
def audit_page(): return render_template("audit.html", logs=AuditLog.query.order_by(AuditLog.created_at.desc()).limit(250).all())

@app.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated: return redirect(url_for("dashboard"))
    if request.method == "POST":
        u = User.query.filter_by(username=request.form["username"].strip()).first()
        if u and u.is_active_user and check_password_hash(u.password_hash, request.form["password"]):
            login_user(u); log_action("Вхід","Сесія",details=u.username); db.session.commit()
            return redirect(url_for("dashboard"))
        flash("Неправильний логін або пароль.", "danger")
    return render_template("login.html")

@app.route("/logout", methods=["POST"])
@login_required
def logout():
    log_action("Вихід","Сесія",details=current_user.username); db.session.commit()
    logout_user(); return redirect(url_for("login"))

@app.errorhandler(403)
def forbidden(_): return render_template("error.html", code=403, message="Недостатньо прав для виконання цієї дії."), 403
@app.errorhandler(404)
def not_found(_): return render_template("error.html", code=404, message="Ресурс не знайдено."), 404

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT","5000")), debug=os.getenv("FLASK_DEBUG") == "1")
