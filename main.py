from fastapi import FastAPI
from mysite.api import user, category, subcategory, product, product_image, review, auth
import uvicorn
from mysite.admin.setup import setup_admin


mysite = FastAPI(title='Store Project')
mysite.include_router(user.user_router)
mysite.include_router(category.category_router)
mysite.include_router(subcategory.subcategory_router)
mysite.include_router(product.product_router)
mysite.include_router(product_image.product_image_router)
mysite.include_router(review.review_router)
mysite.include_router(auth.auth_router)
setup_admin(mysite)





if __name__ == '__main__':
    uvicorn.run(mysite, host='127.0.0.1', port=8002)