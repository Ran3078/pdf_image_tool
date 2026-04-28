import os
import sys
import uuid

def rename_images(folder, prefix="img", start=1, digits=3):
    """重命名資料夾中的圖片檔案"""
    exts = {'.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff', '.webp'}
    # 1. 收集目标图片并排序
    files = [f for f in os.listdir(folder) if os.path.splitext(f)[1].lower() in exts]
    files.sort()

    if not files:
        return 0, []

    temp_names = []
    renamed_files = []
    
    # 2. 第一遍：全部改成临时名（带 uuid 保证不会冲突）
    for f in files:
        ext = os.path.splitext(f)[1].lower()
        tmp = f"{prefix}_tmp_{uuid.uuid4().hex}{ext}"
        os.rename(os.path.join(folder, f), os.path.join(folder, tmp))
        temp_names.append(tmp)

    # 3. 第二遍：把临时名按排序改成最终的连续编号
    count = 0
    for i, tmp in enumerate(sorted(temp_names), start=start):
        ext = os.path.splitext(tmp)[1].lower()
        final = f"{prefix}_{i:0{digits}d}{ext}"
        os.rename(os.path.join(folder, tmp), os.path.join(folder, final))
        renamed_files.append(final)
        count += 1

    return count, renamed_files

if __name__ == "__main__":
    target_folder = sys.argv[1] if len(sys.argv) > 1 else os.getcwd()
    count, files = rename_images(target_folder)
    print(f"Renamed {count} images in {target_folder}")
    for file in files:
        print(f"  -> {file}")