from flask import Flask, request, jsonify
from flask_cors import CORS
from sqlalchemy.exc import SQLAlchemyError
from database import engine, SessionLocal, Base
from models import Task

# Create all database tables
Base.metadata.create_all(bind=engine)

# Initialize Flask app
app = Flask(__name__)
CORS(app)

# Dependency to get database session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ─── Helper function to get a single database session ─────────────────────────
def get_db_session():
    return SessionLocal()


# ────────────────────────────────────────────────────────────────────────────
# API ENDPOINTS
# ────────────────────────────────────────────────────────────────────────────

@app.route("/", methods=["GET"])
def home():
    
    return jsonify({"message": "Task API is running!"}), 200


# ─── GET ALL TASKS ────────────────────────────────────────────────────────────
@app.route("/tasks", methods=["GET"])
def get_all_tasks():
    try:
        db = get_db_session()
        query = db.query(Task)
        
        # Optional filter by status
        status = request.args.get("status")
        if status:
            query = query.filter(Task.status == status)
        
        tasks = query.all()
        db.close()
        
        return jsonify([task.to_dict() for task in tasks]), 200
    
    except SQLAlchemyError as e:
        db.close()
        return jsonify({"error": "Database error", "details": str(e)}), 500
    except Exception as e:
        return jsonify({"error": "Internal server error", "details": str(e)}), 500


# ─── GET TASK BY ID ───────────────────────────────────────────────────────────
@app.route("/tasks/<int:task_id>", methods=["GET"])
def get_task(task_id):
    try:
        db = get_db_session()
        task = db.query(Task).filter(Task.id == task_id).first()
        db.close()
        
        if not task:
            return jsonify({"error": "Task not found"}), 404
        
        return jsonify(task.to_dict()), 200
    
    except SQLAlchemyError as e:
        db.close()
        return jsonify({"error": "Database error", "details": str(e)}), 500
    except Exception as e:
        return jsonify({"error": "Internal server error", "details": str(e)}), 500


# ─── CREATE NEW TASK ──────────────────────────────────────────────────────────
@app.route("/tasks", methods=["POST"])
def add_task():
    try:
        data = request.get_json()
        
        # Validation
        if not data or "title" not in data:
            return jsonify({"error": "Title is required"}), 400
        
        title = data.get("title", "").strip()
        if not title:
            return jsonify({"error": "Title cannot be empty"}), 400
        
        # Create new task
        db = get_db_session()
        new_task = Task(
            title=title,
            description=data.get("description", "").strip() or None,
            status=data.get("status", "en cours")
        )
        
        db.add(new_task)
        db.commit()
        db.refresh(new_task)
        task_dict = new_task.to_dict()
        db.close()
        
        return jsonify(task_dict), 201
    
    except SQLAlchemyError as e:
        db.rollback()
        db.close()
        return jsonify({"error": "Database error", "details": str(e)}), 500
    except Exception as e:
        return jsonify({"error": "Internal server error", "details": str(e)}), 500


# ─── UPDATE TASK ──────────────────────────────────────────────────────────────
@app.route("/tasks/<int:task_id>", methods=["PUT"])
def edit_task(task_id):
    try:
        db = get_db_session()
        task = db.query(Task).filter(Task.id == task_id).first()
        
        if not task:
            db.close()
            return jsonify({"error": "Task not found"}), 404
        
        data = request.get_json()
        if not data:
            db.close()
            return jsonify({"error": "No data provided"}), 400
        
        # Update fields if provided
        if "title" in data:
            title = data.get("title", "").strip()
            if not title:
                db.close()
                return jsonify({"error": "Title cannot be empty"}), 400
            task.title = title
        
        if "description" in data:
            task.description = data.get("description", "").strip() or None
        
        if "status" in data:
            task.status = data.get("status")
        
        db.commit()
        db.refresh(task)
        task_dict = task.to_dict()
        db.close()
        
        return jsonify(task_dict), 200
    
    except SQLAlchemyError as e:
        db.rollback()
        db.close()
        return jsonify({"error": "Database error", "details": str(e)}), 500
    except Exception as e:
        return jsonify({"error": "Internal server error", "details": str(e)}), 500


# ─── DELETE TASK ──────────────────────────────────────────────────────────────
@app.route("/tasks/<int:task_id>", methods=["DELETE"])
def remove_task(task_id):
    try:
        db = get_db_session()
        task = db.query(Task).filter(Task.id == task_id).first()
        
        if not task:
            db.close()
            return jsonify({"error": "Task not found"}), 404
        
        db.delete(task)
        db.commit()
        db.close()
        
        return jsonify({"message": f"Task {task_id} deleted successfully"}), 200
    
    except SQLAlchemyError as e:
        db.rollback()
        db.close()
        return jsonify({"error": "Database error", "details": str(e)}), 500
    except Exception as e:
        return jsonify({"error": "Internal server error", "details": str(e)}), 500


# ─── ERROR HANDLERS ───────────────────────────────────────────────────────────
@app.errorhandler(400)
def bad_request(error):
    return jsonify({"error": "Bad request"}), 400

@app.errorhandler(404)
def not_found(error):
    return jsonify({"error": "Endpoint not found"}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({"error": "Internal server error"}), 500


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
