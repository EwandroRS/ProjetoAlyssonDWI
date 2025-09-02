
# Config Imports
from .Config.config import settings
from .Adapters.Database.db import SessionLocal, engine, Base

# Models Import
from .Models.user import User 




def run():
    print(f"App: {settings.APP_NAME} | Env: {settings.ENV} | DB: {settings.DATABASE_URL}")
    print(f"Running {settings.APP_NAME} in {settings.ENV} mode...")
    Base.metadata.create_all(bind=engine)
    print("----------------------")
    print(f"\n Database tables created.")
    db = SessionLocal()
    try:
        # evita duplicar o mesmo e-mail em execuções repetidas
        email = "test@example.com"
        user = db.query(User).filter(User.email == email).first()
        if not user:
            user = User(email=email, name="Test User")
            db.add(user)
            db.commit()
            db.refresh(user)
            print(f"Inserted user id={user.id}")

        # listar
        users = db.query(User).all()
        print("Users:", [(u.id, u.email, u.name) for u in users])
    finally:
        db.close()
        


# Run the application
run()