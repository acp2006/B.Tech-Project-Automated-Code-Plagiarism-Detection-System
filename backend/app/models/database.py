import datetime
from typing import Optional
from sqlalchemy import create_engine, Column, String, Integer, Float, ForeignKey, DateTime, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship, sessionmaker

# Local Database Connection String - 100% Free & Private (Supports SQLite & PostgreSQL)
DATABASE_URL = "sqlite:///./veritas_institutional.db"

Base = declarative_base()
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

class InstitutionCourse(Base):
    __tablename__ = "courses"
    id = Column(String, primary_key=True, index=True) # e.g., "CSE3001"
    title = Column(String, nullable=False)           # e.g., "Design & Analysis of Algorithms"
    instructor_name = Column(String, nullable=False)
    
    assignments = relationship("Assignment", back_populates="course", cascade="all, delete-orphan")

class Assignment(Base):
    __tablename__ = "assignments"
    id = Column(Integer, primary_key=True, autoincrement=True)
    course_id = Column(String, ForeignKey("courses.id"), nullable=False)
    title = Column(String, nullable=False)           # e.g., "Lab 3: Binary Search Tree Analysis"
    created_at = Column(DateTime, default=lambda: datetime.datetime.now(datetime.timezone.utc))
    
    course = relationship("InstitutionCourse", back_populates="assignments")
    submissions = relationship("Submission", back_populates="assignment", cascade="all, delete-orphan")

class Submission(Base):
    __tablename__ = "submissions"
    id = Column(String, primary_key=True, index=True) # Unique ID
    assignment_id = Column(Integer, ForeignKey("assignments.id"), nullable=False)
    student_id = Column(String, index=True, nullable=False) # e.g., "23BCT0070"
    submission_language = Column(String, nullable=False) # e.g., "python", "java"
    raw_code_payload = Column(Text, nullable=False)
    uploaded_at = Column(DateTime, default=lambda: datetime.datetime.now(datetime.timezone.utc))
    
    assignment = relationship("Assignment", back_populates="submissions")
    flags = relationship("PlagiarismFlag", back_populates="primary_submission", cascade="all, delete-orphan")

class PlagiarismFlag(Base):
    __tablename__ = "plagiarism_flags"
    id = Column(Integer, primary_key=True, autoincrement=True)
    submission_id = Column(String, ForeignKey("submissions.id"), nullable=False)
    matched_student_id = Column(String, nullable=False)
    
    # Intuitive percentage scores to present cleanly to educators
    text_copy_percentage = Column(Float, default=0.0)      # From Winnowing Engine
    structural_copy_percentage = Column(Float, default=0.0) # From Tree-sitter AST Engine
    ai_paraphrase_percentage = Column(Float, default=0.0)   # From CodeBERT Semantic Engine
    
    # Plain text simple summary for non-technical users
    plain_language_summary = Column(Text, nullable=False)
    
    primary_submission = relationship("Submission", back_populates="flags")

def initialize_institutional_database():
    """Run this once at boot to build the relational storage tables locally."""
    Base.metadata.create_all(bind=engine)

# Initialize schema on module load
initialize_institutional_database()
