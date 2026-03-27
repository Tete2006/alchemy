from mdt import *

engine = create_engine("sqlite:///biblioteca.db", echo=True)

Base.metadata.create_all(engine)

SessionLocal = sessionmaker(bind=engine)
session = SessionLocal()