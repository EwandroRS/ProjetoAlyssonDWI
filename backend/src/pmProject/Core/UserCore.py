from pmProject.Models.user import User
from pmProject.Adapters.Database.db import SessionLocal

def checkMoneyBalance(user_id: int) -> float:
    session = SessionLocal()
    try:
        user = session.get(User, user_id)  
        if user:
            return user.balance
        return 0
    finally:
        session.close()

def updateUserBalance(user_id: int, amount: float) -> bool:
    session = SessionLocal()
    try:
        user = session.get(User, user_id)
        if user:
            user.balance += amount
            session.commit()
            return True
        return False
    finally:
        session.close()


def isRegisteredWorker(user_id: int) -> bool:
    session = SessionLocal()
    try:
        user = session.get(User, user_id)
        if user:
            return user.is_worker
        return False
    finally:
        session.close()