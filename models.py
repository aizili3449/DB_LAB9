from sqlalchemy import create_engine, Column, Integer, String, ForeignKey, Date, Numeric
from sqlalchemy.orm import declarative_base, relationship, sessionmaker

engine = create_engine("mysql+pymysql://root:VotreMdp@localhost/universite")
Session = sessionmaker(bind=engine)
Base = declarative_base()

class Etudiant(Base):
    __tablename__ = "ETUDIANT"
    id = Column(Integer, primary_key=True, autoincrement=True)
    nom = Column(String(100), nullable=False)
    email = Column(String(150), nullable=False, unique=True)
    inscriptions = relationship("Inscription", back_populates="etudiant")

class Professeur(Base):
    __tablename__ = "PROFESSEUR"
    id = Column(Integer, primary_key=True, autoincrement=True)
    nom = Column(String(100), nullable=False)
    email = Column(String(150), nullable=False, unique=True)
    departement = Column(String(100))
    enseignements = relationship("Enseignement", back_populates="professeur")

class Cours(Base):
    __tablename__ = "COURS"
    id = Column(Integer, primary_key=True, autoincrement=True)
    titre = Column(String(150), nullable=False)
    credits = Column(Integer, nullable=False, default=3)
    enseignements = relationship("Enseignement", back_populates="cours")
    inscriptions = relationship("Inscription", back_populates="cours")
    examens = relationship("Examen", back_populates="cours")

class Enseignement(Base):
    __tablename__ = "ENSEIGNEMENT"
    id = Column(Integer, primary_key=True, autoincrement=True)
    professeur_id = Column(Integer, ForeignKey("PROFESSEUR.id"), nullable=False)
    cours_id = Column(Integer, ForeignKey("COURS.id"), nullable=False)
    semestre = Column(String(20), nullable=False)
    professeur = relationship("Professeur", back_populates="enseignements")
    cours = relationship("Cours", back_populates="enseignements")

class Inscription(Base):
    __tablename__ = "INSCRIPTION"
    id = Column(Integer, primary_key=True, autoincrement=True)
    etudiant_id = Column(Integer, ForeignKey("ETUDIANT.id"), nullable=False)
    cours_id = Column(Integer, ForeignKey("COURS.id"), nullable=False)
    date_inscription = Column(Date, nullable=False)
    etudiant = relationship("Etudiant", back_populates="inscriptions")
    cours = relationship("Cours", back_populates="inscriptions")

class Examen(Base):
    __tablename__ = "EXAMEN"
    id = Column(Integer, primary_key=True, autoincrement=True)
    cours_id = Column(Integer, ForeignKey("COURS.id"), nullable=False)
    date_examen = Column(Date, nullable=False)
    note_max = Column(Numeric(5, 2), nullable=False, default=20.00)
    cours = relationship("Cours", back_populates="examens")

if __name__ == "__main__":
    Base.metadata.create_all(engine)
    print("Tables created successfully.")
