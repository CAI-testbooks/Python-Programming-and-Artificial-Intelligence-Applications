import os
from PIL import Image
import imagehash


def remove_redundant_images(image_dir='cleaned_images', output_dir='unique_images'):
    """
    去除重复的图片，基于感知哈希值。

    Args:
        image_dir (字符串): 原始图片目录。
        output_dir (字符串): 去除冗余后图片的保存目录。
    """
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    hashes = set()
    for img_name in os.listdir(image_dir):
        img_path = os.path.join(image_dir, img_name)
        try:
            with Image.open(img_path) as img:
                # 计算图片的感知哈希值
                img_hash = imagehash.phash(img)
                if img_hash in hashes:
                    print(f"Removed redundant image: {img_name}")
                    continue

                hashes.add(img_hash)

                # 保存唯一图片
                img.save(os.path.join(output_dir, img_name))
        except Exception as e:
            print(f"Error processing {img_name}: {e}")


# 调用函数去除冗余图片
remove_redundant_images()
