# src/service/permission_service.py
from sqlmodel import Session, select
from ..model.role_permission_link import RolePermissionLink
from ..model.role_model import Role
from ..model.permission_model import Permission

class PermissionService:
    # ... 之前的 init_default_permissions 等方法 ...

    @staticmethod
    def add_permission_to_role(session: Session, role_id: int, permission_id: int):
        """
        给角色添加权限
        """
        # 1. 验证角色和权限是否存在 (逻辑检查)
        role = session.get(Role, role_id)
        permission = session.get(Permission, permission_id)
        if not role or not permission:
            return {"success": False, "message": "角色或权限不存在"}

        # 2. 检查是否已经存在该关联，避免重复添加
        statement = select(RolePermissionLink).where(
            RolePermissionLink.role_id == role_id,
            RolePermissionLink.permission_id == permission_id
        )
        existing_link = session.exec(statement).first()
        
        if existing_link:
            return {"success": False, "message": "该角色已拥有此权限"}

        # 3. 创建关联记录
        new_link = RolePermissionLink(role_id=role_id, permission_id=permission_id)
        session.add(new_link)
        session.commit()
        return {"success": True, "message": "权限分配成功"}

    @staticmethod
    def remove_permission_from_role(session: Session, role_id: int, permission_id: int):
        """
        从角色中删除权限
        """
        # 1. 查找关联记录
        statement = select(RolePermissionLink).where(
            RolePermissionLink.role_id == role_id,
            RolePermissionLink.permission_id == permission_id
        )
        link = session.exec(statement).first()

        if not link:
            return {"success": False, "message": "关联关系不存在，无需删除"}

        # 2. 执行物理删除
        session.delete(link)
        session.commit()
        return {"success": True, "message": "权限移除成功"}