import os

def setup_test_environment(user_id, task_id):
    base_dir = "../data/merge-mass-intens"
    prefix = f"{user_id}-{task_id}"
    
    # 1. 创建所需的三个文件夹
    paths = [
        os.path.join(base_dir, f"{prefix}-upload"),
        os.path.join(base_dir, f"{prefix}-group"),
        os.path.join(base_dir, f"{prefix}-output")
    ]
    
    for path in paths:
        os.makedirs(path, exist_ok=True)
        print(f"创建目录: {path}")

    # 2. 生成模拟的 group 文件
    group_file_path = os.path.join(base_dir, f"{prefix}-group", f"{prefix}-group.csv")
    with open(group_file_path, "w", encoding="utf-8") as f:
        f.write("sample,group\n")
        f.write("test_sample_1,A\n")
        f.write("test_sample_2,B\n")
    print(f"生成模拟分组文件: {group_file_path}")

    print("\n--- 环境准备完毕 ---")
    print(f"请确保在 {prefix}-upload 目录下放入了至少一个待处理的 CSV 文件。")

if __name__ == "__main__":
    setup_test_environment(user_id="1", task_id="101")