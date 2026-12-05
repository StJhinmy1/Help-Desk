from flask import Blueprint, render_template, request, flash, jsonify, redirect, url_for, current_app
from flask_login import login_required, current_user
from .models import Ticket, User, TicketResponse
from . import db
import json
from werkzeug.utils import secure_filename
import uuid
import os


views = Blueprint("views", __name__)

ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg"}

def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS

@views.route("/")
@login_required
def home():
    if current_user.admin:
        return redirect(url_for("views.admin"))
    return redirect(url_for("views.Abrir_chamado"))


@views.route("/abrir_chamados", methods=["GET", "POST"])
@login_required
def Abrir_chamado():
    users = User.query.order_by(User.first_name.asc()).all() if current_user.admin else []

    if request.method == "POST":
        problem = request.form.get("problem")
        department = request.form.get("department")
        ticket = request.form.get("ticket")
        file = request.files.get("attachment")

        target_user_id = current_user.id
        
        if current_user.admin:
            selected_user_id = request.form.get("user_id")
            if selected_user_id:
                target_user = User.query.get(selected_user_id)
                if not target_user:
                    flash("Usuário selecionado não encontrado.", category="error")
                    return render_template("create_ticket.html", user=current_user, users=users)
                target_user_id = target_user.id

        if not problem or not department:
            flash("Selecione uma categoria para abrir o chamado", category="error")
        elif not ticket or len(ticket) < 1:
            flash("Ticket is too short", category="error")
        elif file and file.filename != "" and not allowed_file(file.filename):
            flash("Formato inválido. Envie apenas imagens (PNG, JPG, JPEG).", category="error")
        else:
            filename = None

            if file and file.filename != "":
                ext = file.filename.rsplit(".", 1)[1].lower()
                filename = secure_filename(f"{uuid.uuid4().hex}.{ext}")
                upload_folder = os.path.join(current_app.root_path, "static", "uploads")
                os.makedirs(upload_folder, exist_ok=True)
                file.save(os.path.join(upload_folder, filename))

            new_ticket = Ticket(
                problem=problem,
                department=department,
                data=ticket,
                user_id=target_user_id,
                attachment=filename
            )

            db.session.add(new_ticket)
            db.session.commit()
            flash("Chamado aberto", category="success")
            return redirect(url_for("views.Abrir_chamado"))

    return render_template("create_ticket.html", user=current_user, users=users)

@views.route("/delete-ticket", methods=["POST"])
def delete_ticket():
    ticket = json.loads(request.data)
    ticketId = ticket["ticketId"]
    ticket = Ticket.query.get(ticketId)

    if ticket:
        if ticket.user_id == current_user.id:
            db.session.delete(ticket)
            db.session.commit()
    return jsonify({})

@views.route("/admin/chamados")
@login_required
def admin():
    if not current_user.admin:
        flash("Acesso negado", category="error")
        return redirect(url_for("views.Abrir_chamado"))

    tickets = Ticket.query.order_by(Ticket.date.desc()).all()
    return render_template("tickets.html", user=current_user, tickets=tickets)

@views.route("/admin/update/<int:ticket_id>", methods=["POST"])
@login_required
def update_ticket(ticket_id):
    if not current_user.admin:
        flash("Acesso negado", category="error")
        return redirect(url_for("views.Abrir_chamado"))

    ticket = Ticket.query.get_or_404(ticket_id)
    ticket.status = request.form.get("status")
    ticket.response = request.form.get("response")
    ticket.handled_by = current_user.first_name

    db.session.commit()
    flash(f"Chamado #{ticket.id} atualizado por {current_user.first_name}", category="success")
    return redirect(url_for("views.admin"))


@views.route("/admin/users", methods=["GET", "POST"])
@login_required
def manage_users():
    if not current_user.admin:
        flash("Acesso negado", category="error")
        return redirect(url_for("views.Abrir_chamado"))

    users = User.query.order_by(User.admin.desc(), User.first_name.asc()).all()
    return render_template("admin.html", user=current_user, users=users)

@views.route("/admin/toggle-admin/<int:user_id>", methods=["POST"])
@login_required
def toggle_admin(user_id):
    if not current_user.admin:
        flash("Acesso negado", category="error")
        return redirect(url_for("views.Abrir_chamado"))

    target_user = User.query.get_or_404(user_id)

    target_user.admin = not target_user.admin
    db.session.commit()

    status = "admin"

    return redirect(url_for("views.manage_users"))




@views.route('/answer-ticket/<int:ticket_id>', methods=['GET', 'POST'])
@login_required
def answer_ticket(ticket_id):
    if not current_user.admin:
        flash("Acesso negado", category="error")
        return redirect(url_for("views.Abrir_chamado"))

    ticket = Ticket.query.get_or_404(ticket_id)

    if request.method == 'POST':
        new_problem = request.form.get("problem")
        if new_problem:
            ticket.problem = new_problem

        ticket.status = request.form.get("status")
        ticket.handled_by = current_user.first_name

        response_text = (request.form.get("response") or "").strip()
        if response_text:
            new_reply = TicketResponse(
                message=response_text,
                ticket_id=ticket.id,
                user_id=current_user.id
            )
            db.session.add(new_reply)


        db.session.commit()
        flash(f"Chamado #{ticket.id} atualizado por {current_user.first_name}", category="success")
        return redirect(url_for("views.admin"))

    return render_template('answer_ticket.html', user=current_user, ticket=ticket)


@views.route("/meus-chamados/<int:ticket_id>")
@login_required
def view_ticket(ticket_id):
    ticket = Ticket.query.get_or_404(ticket_id)

    if ticket.user_id != current_user.id and not current_user.admin:
        flash("Você não tem permissão para acessar esse chamado", category="error")
        return redirect(url_for("views.my_tickets"))

    return render_template("ticket_detail.html", user=current_user, ticket=ticket)

@views.route("/meus-chamados")
@login_required
def my_tickets():
    tickets = Ticket.query.filter_by(user_id=current_user.id).order_by(Ticket.date.desc()).all()
    return render_template("my_tickets.html", user=current_user, tickets=tickets)