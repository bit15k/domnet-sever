# src/database.py
from sqlmodel import SQLModel, Session, create_engine, select
# 注意：这里依然使用函数内导入来避免循环依赖

# --- 种子数据定义 (把数据从 Service 挪到这里) ---
ADMIN_USER_DATA = {
    "username": "admin",
    "password": "admin123",
    "nickname": "超级管理员"
}
INIT_PERMISSIONS = [
    {"code": "merge_results", "name": "Merge Results", "description": "合并结果权限"},
    {"code": "classification", "name": "Classification", "description": "分类权限"},
    {"code": "reaction_results", "name": "Reaction Results", "description": "反应结果权限"},
    {"code": "alpha_diversity", "name": "Alpha diversity", "description": "Alpha 多样性权限"},
    {"code": "mass_pmd_network", "name": "Mass PMD Network", "description": "质量 PMD 网络权限"},
    {"code": "user:add", "name": "增加用户", "description": "创建新用户的权限"},
    {"code": "user:delete", "name": "删除用户", "description": "删除现有用户的权限"},
    {"code": "user:edit", "name": "修改用户", "description": "修改用户信息的权限"},
    {"code": "user:query", "name": "查询用户", "description": "查看用户列表和详情的权限"},
]
# 新增角色初始化数据
INIT_ROLES = [
    {"code": "role:admin", "name": "超级管理员", "description": "拥有系统所有权限"},
    {"code": "role:user", "name": "普通用户", "description": "拥有基础分析查看权限"},
]
# 新增：算法表初始化数据
INIT_ALGORITHMS = [
    {"algorithm_tag": "build_network", "name": "网络构建", "description": "基于质量数 pmd 构建分子网络分析"},
    {"algorithm_tag": "classify_molform", "name": "分子式分类", "description": "对分子式数据进行类别划分与归类"},
    {"algorithm_tag": "match_reactions", "name": "反应匹配", "description": "基于强度变化进行反应转化路径匹配"},
    {"algorithm_tag": "merge_and_diversity", "name": "分子式合并与多样性", "description": "集成分子式合并计算及多样性指数分析"},
    {"algorithm_tag": "merge_mass_intens", "name": "精确质量合并", "description": "基于精确质量数合并强度表与元素组成表"},
    {"algorithm_tag": "merge_molform_intens", "name": "分子式合并", "description": "基于分子式合并强度表与元素组成表"},
]



# ------------------------------------------

sqlite_url = "sqlite:///database.db"
engine = create_engine(sqlite_url)

def get_session():
    with Session(engine) as session:
        yield session
def init_db():
    # 延迟导入所有模型，防止循环引用
# 修改导入行，添加 Algorithm
    from .model import User, Permission, Role, UserRoleLink, RolePermissionLink, Algorithm
    from .auth import get_password_hash 

    SQLModel.metadata.create_all(engine)
    
    with Session(engine) as session:
        # --- 1. 初始化权限 ---
        for p_data in INIT_PERMISSIONS:
            found = session.exec(select(Permission).where(Permission.code == p_data["code"])).first()
            if not found:
                session.add(Permission(**p_data))
        
        # --- 2. 初始化角色 ---
        for r_data in INIT_ROLES:
            found = session.exec(select(Role).where(Role.code == r_data["code"])).first()
            if not found:
                session.add(Role(**r_data))
        #  初始化算法表 ---
        for a_data in INIT_ALGORITHMS:
            # 这里的 Algorithm.algorithm_tag 必须匹配实体类的定义
            # a_data["algorithm_tag"] 必须匹配上面定义的字典键名
            found = session.exec(
                select(Algorithm).where(Algorithm.algorithm_tag == a_data["algorithm_tag"])
            ).first()
            
            if not found:
                session.add(Algorithm(**a_data))
        # --- 3. 初始化超级管理员用户 ---
        admin_user = session.exec(select(User).where(User.username == ADMIN_USER_DATA["username"])).first()
        if not admin_user:
            admin_user = User(
                username=ADMIN_USER_DATA["username"],
                password=get_password_hash(ADMIN_USER_DATA["password"]),
                nickname=ADMIN_USER_DATA["nickname"]
            )
            session.add(admin_user)
        
        # 必须先 commit 才能确保上面创建的对象拿到数据库生成的 ID
        session.commit()
        session.refresh(admin_user)

        # --- 4. 关联：用户 <-> 角色 (Admin 用户 绑定 超级管理员角色) ---
        admin_role = session.exec(select(Role).where(Role.code == "role:admin")).first()
        if admin_user and admin_role:
            # 检查是否已关联
            link_exists = session.exec(select(UserRoleLink).where(
                UserRoleLink.user_id == admin_user.id,
                UserRoleLink.role_id == admin_role.id
            )).first()
            if not link_exists:
                session.add(UserRoleLink(user_id=admin_user.id, role_id=admin_role.id))

        # --- 5. 关联：角色 <-> 权限 (超级管理员角色 绑定 所有权限) ---
        if admin_role:
            all_permissions = session.exec(select(Permission)).all()
            for perm in all_permissions:
                # 检查此角色是否已拥有该权限
                p_link_exists = session.exec(select(RolePermissionLink).where(
                    RolePermissionLink.role_id == admin_role.id,
                    RolePermissionLink.permission_id == perm.id
                )).first()
                if not p_link_exists:
                    session.add(RolePermissionLink(role_id=admin_role.id, permission_id=perm.id))
            
        session.commit()