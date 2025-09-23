from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.models.admin import Admin
from app.schemas.admin import AdminCreate, AdminLogin

async def create_admin(db: AsyncSession, admin: AdminCreate):
    db_admin = Admin(
        admin_name=admin.admin_name,
        user_name=admin.user_name,
        password=admin.password,  
        admin_id=admin.admin_id,
        dob=admin.dob,
        email=admin.email,
        phone=admin.phone,
    )
    db.add(db_admin)
    await db.commit()
    await db.refresh(db_admin)
    return db_admin

async def authenticate_admin(db: AsyncSession, login_data: AdminLogin):
    result = await db.execute(select(Admin).where(Admin.user_name == login_data.user_name))
    db_admin = result.scalars().first()
    if db_admin and db_admin.password == login_data.password:
        return db_admin
    return None
