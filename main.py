from fastapi import FastAPI,Depends
from fastapi.middleware.cors import CORSMiddleware 
from models import Product
from config import session,engine
import database_model
from sqlalchemy.orm import Session

app=FastAPI()
app.add_middleware(CORSMiddleware,
                   allow_origins="http://localhost:3000",
                   allow_methods=["*"],
                   allow_headers=["*"]
)


database_model.Base.metadata.create_all(bind=engine)



@app.get("/")
def greet():
     return "hi adithya"

products=[Product(id=1,name="phone",des="normal phone",price=15000,quantity=10),
          Product(id=2,name="laptop",des="gaming",price=100000,quantity=5),
          Product(id=3,name="pen",des="blue ink",price=10,quantity=100),
          Product(id=4,name="tab",des="watching videos",price=10000,quantity=10)]

def get_db():
     db=session()
     try:
          yield db
     finally:
          db.close()

def init_db():
    db = session()
    count=db.query(database_model.Product).count
    if count==0:
     try:
          for product in products:
               db.add(database_model.Product(**product.model_dump()))

          db.commit()

     except Exception as e:
          db.rollback()
          print("Error:", e)

     finally:
          db.close()


init_db()

@app.get("/products")
def get_all_products(db: Session = Depends(get_db)):
     db_products=db.query(database_model.Product).all()
     return db_products

@app.get("/getProducts")
def get_product_by_id(id:int, db:Session =Depends(get_db)):
     db_product=db.query(database_model.Product).filter(database_model.Product.id==id).first()
     if db_product:
          return db_product
     return "product not found"

@app.post("/products")
def add_product(product:Product, db:Session = Depends(get_db)):
     db.add(database_model.Product(**product.model_dump()))
     db.commit()
     return product

@app.put("/products/{id}")
def update_product(id: int,product:Product,db:Session =Depends(get_db)):
     db_product=db.query(database_model.Product).filter(database_model.Product.id==id).first()
     if db_product:
          db_product.name=product.name
          db_product.des=product.des
          db_product.price=product.price
          db_product.quantity=product.quantity
          db.commit()
          return "updated successfully"
     else:
          return "product not found"
     
@app.delete("/products/{id}")
def delete_product(id:int, db:Session = Depends(get_db)):
     db_product=db.query(database_model.Product).filter(database_model.Product.id==id).first()
     if db_product:
          db.delete(db_product)
          db.commit()
          return "deleted successfully"
     else:
        return "product not found"