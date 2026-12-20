import cv2
import os

def remove_low_quality_images(image_dir='snow_images', output_dir='cleaned_images',blur_threshold=100):
    '''
    去除模糊的低质量图片。

    Args:
        image_dir(字符串):原始图片目录。
        output_dir(字符串〕:清洗后图片的保存目录。
        blur_threshold(整型〕:模糊闽值,低于该值的图片将被移除。
    '''
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    for img_name in os.listdir(image_dir):
        img_path = os.path.join(image_dir, img_name)
        try:
            # 读取图像
            img = cv2.imread(img_path)
            if img is None:
                continue
            # 计算图像的拉普拉斯方差,作为清晰度指标
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            laplacian_var = cv2.Laplacian(gray, cv2.CV_64F).var()
            # 如果清晰度低于同值、则跳过
            if laplacian_var < blur_threshold:
                print(f"Removed low-quality image:{img_name}")
                continue
            # 保存清晰的图片
            cv2.imwrite(os.path.join(output_dir, img_name), img)
        except Exception as e:
            print(f"Error processing {img_name}: {e} ")

# 调用函数清洗数据
remove_low_quality_images()