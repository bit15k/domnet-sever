# src/service/user_service.py
from sqlmodel import Session, select
from ..model.user_role_link import UserRoleLink
from ..model.user_model import User
from ..model.role_model import Role
from ..model.user_permission_link import UserPermissionLink # 关联实体
from ..model.permission_model import Permission
from ..auth import get_password_hash # 用于创建和修改密码
from sqlmodel import Session, select
from ..model.user_model import User
from ..model.role_model import Role
from ..model.permission_model import Permission
from ..model.user_role_link import UserRoleLink #
from ..model.role_permission_link import RolePermissionLink #
from ..model.user_permission_link import UserPermissionLink

class UserService:
    @staticmethod
    def get_user_auth_context(session: Session, user_id: int):
        """
        获取用户的授权上下文：包含基本信息、所属角色、以及合并去重后的总权限集
        """
        # 1. 获取用户信息
        user = session.get(User, user_id)
        if not user:
            return None

        # 2. 查询该用户拥有的所有角色 (通过 UserRoleLink 逻辑关联)
        role_stmt = (
            select(Role)
            .join(UserRoleLink, Role.id == UserRoleLink.role_id)
            .where(UserRoleLink.user_id == user_id)
        )
        roles = session.exec(role_stmt).all()
        role_ids = [r.id for r in roles]

        # 3. 查询角色关联的权限 (通过 RolePermissionLink 逻辑关联)
        role_permissions = []
        if role_ids:
            rp_stmt = (
                select(Permission)
                .join(RolePermissionLink, Permission.id == RolePermissionLink.permission_id)
                .where(RolePermissionLink.role_id.in_(role_ids))
            )
            role_permissions = session.exec(rp_stmt).all()

        # 4. 查询用户直接关联的权限 (通过 UserPermissionLink 逻辑关联)
        up_stmt = (
            select(Permission)
            .join(UserPermissionLink, Permission.id == UserPermissionLink.permission_id)
            .where(UserPermissionLink.user_id == user_id)
        )
        user_direct_permissions = session.exec(up_stmt).all()

        # 5. 合并并去重：使用字典以权限 code 为 Key 进行去重
        permission_map = {}
        # 先存入角色权限，再存入直接权限（如有冲突，直接权限优先/覆盖，实现去重）
        for p in (role_permissions + user_direct_permissions):
            permission_map[p.code] = p

        return {
            "user": user,
            "roles": [r.code for r in roles], # 返回角色代码列表
            "permissions": list(permission_map.values()) # 返回去重后的权限对象列表
        }