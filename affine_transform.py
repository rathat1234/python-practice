# affine_transform.py
import cv2
import numpy as np
import os

class AffineTransform:
    """Affine 변환 클래스"""
    
    def __init__(self, image_path):
        self.image = cv2.imread(image_path)
        if self.image is None:
            raise ValueError(f"이미지를 불러올 수 없습니다: {image_path}")
        
        self.height, self.width = self.image.shape[:2]
        print(f"이미지 로드: {image_path} ({self.width}x{self.height})")
    
    def translate(self, tx, ty):
        """이동 변환"""
        M = np.float32([[1, 0, tx], [0, 1, ty]])
        
        # 이동 후 이미지가 잘리지 않도록 크기 조정
        new_width = self.width + abs(int(tx))
        new_height = self.height + abs(int(ty))
        
        translated = cv2.warpAffine(self.image, M, (new_width, new_height))
        
        print(f"이동 변환: tx={tx}, ty={ty}")
        return translated
    
    def rotate(self, angle, center=None, scale=1.0):
        """회전 변환"""
        if center is None:
            center = (self.width // 2, self.height // 2)
        
        M = cv2.getRotationMatrix2D(center, angle, scale)
        
        # 회전 후 잘리지 않도록 크기 계산
        cos = np.abs(M[0, 0])
        sin = np.abs(M[0, 1])
        
        new_width = int((self.height * sin) + (self.width * cos))
        new_height = int((self.height * cos) + (self.width * sin))
        
        # 변환 행렬 조정
        M[0, 2] += (new_width / 2) - center[0]
        M[1, 2] += (new_height / 2) - center[1]
        
        rotated = cv2.warpAffine(self.image, M, (new_width, new_height))
        
        print(f"회전 변환: angle={angle}도, scale={scale}")
        return rotated
    
    def scale(self, sx, sy):
        """크기 조정 변환"""
        new_width = int(self.width * sx)
        new_height = int(self.height * sy)
        
        M = np.float32([[sx, 0, 0], [0, sy, 0]])
        scaled = cv2.warpAffine(self.image, M, (new_width, new_height))
        
        print(f"크기 조정: sx={sx}, sy={sy}")
        return scaled
    
    def shear(self, shx, shy):
        """전단 변환"""
        M = np.float32([[1, shx, 0], [shy, 1, 0]])
        
        # 전단 후 크기 계산
        new_width = int(self.width + abs(shx * self.height))
        new_height = int(self.height + abs(shy * self.width))
        
        sheared = cv2.warpAffine(self.image, M, (new_width, new_height))
        
        print(f"전단 변환: shx={shx}, shy={shy}")
        return sheared
    
    def flip(self, mode='horizontal'):
        """반사 변환"""
        if mode == 'horizontal':
            M = np.float32([[-1, 0, self.width], [0, 1, 0]])
            flipped = cv2.warpAffine(self.image, M, (self.width, self.height))
            print("좌우 반사")
        elif mode == 'vertical':
            M = np.float32([[1, 0, 0], [0, -1, self.height]])
            flipped = cv2.warpAffine(self.image, M, (self.width, self.height))
            print("상하 반사")
        else:
            flipped = self.image
        
        return flipped
    
    def transform_3points(self, src_points, dst_points):
        """3점 기반 Affine 변환"""
        src_pts = np.float32(src_points)
        dst_pts = np.float32(dst_points)
        
        M = cv2.getAffineTransform(src_pts, dst_pts)
        
        # 출력 크기 계산
        dst_array = np.array(dst_points)
        max_x = int(np.max(dst_array[:, 0]))
        max_y = int(np.max(dst_array[:, 1]))
        
        transformed = cv2.warpAffine(self.image, M, (max_x + 100, max_y + 100))
        
        print("3점 기반 Affine 변환 완료")
        return transformed, M
    
    def combine_transforms(self, transforms):
        """여러 변환 조합"""
        result = self.image.copy()
        
        for transform_type, params in transforms:
            if transform_type == 'rotate':
                result_temp = AffineTransform.__new__(AffineTransform)
                result_temp.image = result
                result_temp.height, result_temp.width = result.shape[:2]
                result = result_temp.rotate(*params)
            
            elif transform_type == 'translate':
                result_temp = AffineTransform.__new__(AffineTransform)
                result_temp.image = result
                result_temp.height, result_temp.width = result.shape[:2]
                result = result_temp.translate(*params)
            
            elif transform_type == 'scale':
                result_temp = AffineTransform.__new__(AffineTransform)
                result_temp.image = result
                result_temp.height, result_temp.width = result.shape[:2]
                result = result_temp.scale(*params)
        
        print("조합 변환 완료")
        return result
    
    @staticmethod
    def visualize_transform(original, transformed, src_points=None, dst_points=None):
        """변환 시각화"""
        # 원본에 점 표시
        if src_points is not None:
            vis_orig = original.copy()
            for i, (x, y) in enumerate(src_points):
                cv2.circle(vis_orig, (int(x), int(y)), 5, (0, 0, 255), -1)
                cv2.putText(vis_orig, str(i), (int(x)+10, int(y)),
                           cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 255), 2)
        else:
            vis_orig = original
        
        # 변환 이미지에 점 표시
        if dst_points is not None:
            vis_trans = transformed.copy()
            for i, (x, y) in enumerate(dst_points):
                cv2.circle(vis_trans, (int(x), int(y)), 5, (0, 255, 0), -1)
                cv2.putText(vis_trans, str(i), (int(x)+10, int(y)),
                           cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
        else:
            vis_trans = transformed
        
        # 나란히 배치
        h1, w1 = vis_orig.shape[:2]
        h2, w2 = vis_trans.shape[:2]
        
        max_h = max(h1, h2)
        
        combined = np.zeros((max_h, w1 + w2, 3), dtype=np.uint8)
        combined[:h1, :w1] = vis_orig
        combined[:h2, w1:] = vis_trans
        
        # 라벨
        cv2.putText(combined, "ORIGINAL", (10, 30),
                   cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
        cv2.putText(combined, "TRANSFORMED", (w1+10, 30),
                   cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
        
        return combined


# 테스트 코드
if __name__ == "__main__":
    print("=== Affine 변환 테스트 ===\n")
    
    # 테스트 이미지 확인
    if not os.path.exists('sample_gradient.jpg'):
        from image_loader import ImageLoader
        ImageLoader.create_sample_images()
    
    # AffineTransform 생성
    affine = AffineTransform('sample_colorbar.jpg')
    
    # 1. 이동
    print("\n1. 이동 변환")
    translated = affine.translate(tx=100, ty=50)
    cv2.imwrite('affine_translate.jpg', translated)
    
    # 2. 회전
    print("\n2. 회전 변환")
    rotated_45 = affine.rotate(angle=45, scale=1.0)
    cv2.imwrite('affine_rotate_45.jpg', rotated_45)
    
    rotated_90 = affine.rotate(angle=90, scale=0.8)
    cv2.imwrite('affine_rotate_90.jpg', rotated_90)
    
    # 3. 크기 조정
    print("\n3. 크기 조정")
    scaled_up = affine.scale(sx=1.5, sy=1.5)
    cv2.imwrite('affine_scale_up.jpg', scaled_up)
    
    scaled_down = affine.scale(sx=0.5, sy=0.5)
    cv2.imwrite('affine_scale_down.jpg', scaled_down)
    
    scaled_stretch = affine.scale(sx=1.5, sy=0.7)
    cv2.imwrite('affine_scale_stretch.jpg', scaled_stretch)
    
    # 4. 전단
    print("\n4. 전단 변환")
    sheared_x = affine.shear(shx=0.3, shy=0)
    cv2.imwrite('affine_shear_x.jpg', sheared_x)
    
    sheared_y = affine.shear(shx=0, shy=0.3)
    cv2.imwrite('affine_shear_y.jpg', sheared_y)
    
    # 5. 반사
    print("\n5. 반사 변환")
    flipped_h = affine.flip('horizontal')
    cv2.imwrite('affine_flip_horizontal.jpg', flipped_h)
    
    flipped_v = affine.flip('vertical')
    cv2.imwrite('affine_flip_vertical.jpg', flipped_v)
    
    # 6. 3점 기반 변환
    print("\n6. 3점 기반 Affine 변환")
    src_points = [
        [0, 0],                              # 좌상단
        [affine.width - 1, 0],               # 우상단
        [0, affine.height - 1]               # 좌하단
    ]
    
    dst_points = [
        [50, 100],                           # 좌상단 이동
        [affine.width + 50, 50],             # 우상단 이동
        [100, affine.height + 50]            # 좌하단 이동
    ]
    
    transformed, M = affine.transform_3points(src_points, dst_points)
    cv2.imwrite('affine_3points.jpg', transformed)
    
    # 시각화
    vis = AffineTransform.visualize_transform(affine.image, transformed, 
                                               src_points, dst_points)
    cv2.imwrite('affine_3points_vis.jpg', vis)
    
    print(f"\n변환 행렬 M:\n{M}")
    
    # 7. 조합 변환
    print("\n7. 조합 변환 (회전 + 크기 + 이동)")
    combined = affine.combine_transforms([
        ('rotate', (30,)),
        ('scale', (0.8, 0.8)),
        ('translate', (50, 50))
    ])
    cv2.imwrite('affine_combined.jpg', combined)
    
    print("\nAffine 변환 테스트 완료! ✅")