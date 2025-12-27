import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

# class Config:
#     SECRET_KEY = "your_secret_key"
#     SQLALCHEMY_DATABASE_URI = "sqlite:///" + os.path.join(BASE_DIR, "database/reservation.db")
#     SQLALCHEMY_TRACK_MODIFICATIONS = False

# class Config:
#     # Replace root, PASSWORD and ticket_system with your values
#     SQLALCHEMY_DATABASE_URI = "mysql+pymysql://root:PASSWORD@localhost/ticket_system"
#     SQLALCHEMY_TRACK_MODIFICATIONS = False
#     SECRET_KEY = "your_secret_key"

class Config:
    SECRET_KEY = "secret123"
    # SQLALCHEMY_DATABASE_URI = "mysql+pymysql://root:Vaibhav@123@localhost/ticket_system" 
    # SQLALCHEMY_TRACK_MODIFICATIONS = False

#    class Config:
    # SECRET_KEY = "secret123"
    SQLALCHEMY_DATABASE_URI = "mysql+pymysql://root:Vaibhav%40123@127.0.0.1:3306/ticket_system"
    SQLALCHEMY_TRACK_MODIFICATIONS = False



