# image_processor.py
import cv2
import numpy as np
import os

class ImageProcessor:
    """이미지 크기 조정, 자르기, 회전 클래스"""
    
    def __init__(self, image_path):
        self.image = cv2.imread(image_path)
        if self.image is None:
            raise ValueError(f"이미지를 불러올 수 없습니다: {image_path}")
        self.height, self.width = self.image.shape[:2]
        print(f"원본 크기: {self.width} x {self.height}")
    
    def resize_by_size(self, new_width, new_height, interpolation=cv2.INTER_LINEAR):
        """절대 크기로 조정"""
        resized = cv2.resize(self.image, (new_width, new_height), interpolation=interpolation)
        print(f"크기 조정: {new_width} x {new_height}")
        return resized
    
    def resize_by_ratio(self, ratio, interpolation=cv2.INTER_LINEAR):
        """비율로 조정"""
        new_width = int(self.width * ratio)
        new_height = int(self.height * ratio)
        resized = cv2.resize(self.image, (new_width, new_height), interpolation=interpolation)
        print(f"비율 조정 ({ratio}): {new_width} x {new_height}")
        return resized
    
    def resize_keep_aspect(self, max_width=None, max_height=None):
        """종횡비 유지하며 크기 조정"""
        if max_width is None and max_height is None:
            return self.image
        
        ratio = 1.0
        
        if max_width is not None:
            ratio = min(ratio, max_width / self.width)
        
        if max_height is not None:
            ratio = min(ratio, max_height / self.height)
        
        return self.resize_by_ratio(ratio)
    
    def crop(self, x, y, width, height):
        """이미지 자르기"""
        if x < 0 or y < 0 or x + width > self.width or y + height > self.height:
            print("경고: 자르기 영역이 이미지 범위를 벗어났습니다.")
            x = max(0, min(x, self.width))
            y = max(0, min(y, self.height))
            width = min(width, self.width - x)
            height = min(height, self.height - y)
        
        cropped = self.image[y:y+height, x:x+width]
        print(f"자르기: ({x}, {y}) ~ ({x+width}, {y+height})")
        return cropped
    
    def crop_center(self, crop_width, crop_height):
        """중앙 기준으로 자르기"""
        start_x = (self.width - crop_width) // 2
        start_y = (self.height - crop_height) // 2
        return self.crop(start_x, start_y, crop_width, crop_height)
    
    def rotate(self, angle, scale=1.0):
        """이미지 회전"""
        center = (self.width // 2, self.height // 2)
        M = cv2.getRotationMatrix2D(center, angle, scale)
        rotated = cv2.warpAffine(self.image, M, (self.width, self.height))
        print(f"회전: {angle}도")
        return rotated
    
    def flip(self, mode='horizontal'):
        """이미지 뒤집기"""
        if mode == 'horizontal':
            flipped = cv2.flip(self.image, 1)  # 좌우 반전
            print("좌우 반전")
        elif mode == 'vertical':
            flipped = cv2.flip(self.image, 0)  # 상하 반전
            print("상하 반전")
        elif mode == 'both':
            flipped = cv2.flip(self.image, -1)  # 상하좌우 반전
            print("상하좌우 반전")
        else:
            return self.image
        return flipped
    
    def create_thumbnail(self, max_size=200):
        """썸네일 생성 (정사각형)"""
        # 짧은 쪽 기준으로 중앙 자르기
        size = min(self.width, self.height)
        cropped = self.crop_center(size, size)
        
        # 지정된 크기로 조정
        thumbnail = cv2.resize(cropped, (max_size, max_size))
        print(f"썸네일 생성: {max_size} x {max_size}")
        return thumbnail
    
    @staticmethod
    def compare_interpolations(image_path):
        """보간 방법 비교"""
        img = cv2.imread(image_path)
        if img is None:
            print("이미지 로드 실패")
            return
        
        h, w = img.shape[:2]
        
        # 축소 (1/4 크기)
        small_nearest = cv2.resize(img, (w//4, h//4), interpolation=cv2.INTER_NEAREST)
        small_linear = cv2.resize(img, (w//4, h//4), interpolation=cv2.INTER_LINEAR)
        small_cubic = cv2.resize(img, (w//4, h//4), interpolation=cv2.INTER_CUBIC)
        small_area = cv2.resize(img, (w//4, h//4), interpolation=cv2.INTER_AREA)
        
        # 다시 확대 (원본 크기)
        large_nearest = cv2.resize(small_nearest, (w, h), interpolation=cv2.INTER_NEAREST)
        large_linear = cv2.resize(small_linear, (w, h), interpolation=cv2.INTER_LINEAR)
        large_cubic = cv2.resize(small_cubic, (w, h), interpolation=cv2.INTER_CUBIC)
        large_area = cv2.resize(small_area, (w, h), interpolation=cv2.INTER_AREA)
        
        # 저장
        cv2.imwrite('interpolation_nearest.jpg', large_nearest)
        cv2.imwrite('interpolation_linear.jpg', large_linear)
        cv2.imwrite('interpolation_cubic.jpg', large_cubic)
        cv2.imwrite('interpolation_area.jpg', large_area)
        
        print("보간 방법 비교 이미지 생성 완료")
        print("  - interpolation_nearest.jpg (최근접)")
        print("  - interpolation_linear.jpg (선형)")
        print("  - interpolation_cubic.jpg (3차)")
        print("  - interpolation_area.jpg (영역)")


# 테스트 코드
if __name__ == "__main__":
    print("=== 이미지 처리 도구 테스트 ===\n")
    
    # 샘플 이미지 확인
    if not os.path.exists('sample_gradient.jpg'):
        from image_loader import ImageLoader
        ImageLoader.create_sample_images()
    
    # ImageProcessor 생성
    processor = ImageProcessor('sample_gradient.jpg')
    
    # 1. 크기 조정 - 절대 크기
    print("\n1. 크기 조정 - 절대 크기")
    resized_300 = processor.resize_by_size(300, 200)
    cv2.imwrite('processed_resized_300x200.jpg', resized_300)
    
    # 2. 크기 조정 - 비율
    print("\n2. 크기 조정 - 비율")
    resized_50 = processor.resize_by_ratio(0.5)
    cv2.imwrite('processed_resized_50percent.jpg', resized_50)
    
    resized_150 = processor.resize_by_ratio(1.5)
    cv2.imwrite('processed_resized_150percent.jpg', resized_150)
    
    # 3. 종횡비 유지
    print("\n3. 종횡비 유지하며 크기 조정")
    resized_aspect = processor.resize_keep_aspect(max_width=400)
    cv2.imwrite('processed_keep_aspect.jpg', resized_aspect)
    
    # 4. 자르기
    print("\n4. 자르기")
    cropped = processor.crop(100, 50, 400, 300)
    cv2.imwrite('processed_cropped.jpg', cropped)
    
    # 5. 중앙 자르기
    print("\n5. 중앙 자르기")
    cropped_center = processor.crop_center(300, 200)
    cv2.imwrite('processed_cropped_center.jpg', cropped_center)
    
    # 6. 회전
    print("\n6. 회전")
    rotated_45 = processor.rotate(45)
    cv2.imwrite('processed_rotated_45.jpg', rotated_45)
    
    rotated_90 = processor.rotate(90)
    cv2.imwrite('processed_rotated_90.jpg', rotated_90)
    
    # 7. 뒤집기
    print("\n7. 뒤집기")
    flipped_h = processor.flip('horizontal')
    cv2.imwrite('processed_flipped_horizontal.jpg', flipped_h)
    
    flipped_v = processor.flip('vertical')
    cv2.imwrite('processed_flipped_vertical.jpg', flipped_v)
    
    # 8. 썸네일
    print("\n8. 썸네일 생성")
    thumbnail_200 = processor.create_thumbnail(200)
    cv2.imwrite('processed_thumbnail_200.jpg', thumbnail_200)
    
    thumbnail_100 = processor.create_thumbnail(100)
    cv2.imwrite('processed_thumbnail_100.jpg', thumbnail_100)
    
    # 9. 보간 방법 비교
    print("\n9. 보간 방법 비교")
    ImageProcessor.compare_interpolations('sample_colorbar.jpg')
    
    print("\n이미지 처리 테스트 완료! ✅")