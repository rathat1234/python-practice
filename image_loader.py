# image_loader.py
import cv2
import numpy as np
import os

class ImageLoader:
    """이미지 로딩 및 속성 확인 클래스"""
    
    @staticmethod
    def load_image(filepath, mode='color'):
        """
        이미지 로드
        mode: 'color', 'gray', 'unchanged'
        """
        if not os.path.exists(filepath):
            print(f"오류: '{filepath}' 파일을 찾을 수 없습니다.")
            return None
        
        if mode == 'color':
            img = cv2.imread(filepath, cv2.IMREAD_COLOR)
        elif mode == 'gray':
            img = cv2.imread(filepath, cv2.IMREAD_GRAYSCALE)
        elif mode == 'unchanged':
            img = cv2.imread(filepath, cv2.IMREAD_UNCHANGED)
        else:
            print(f"잘못된 모드: {mode}")
            return None
        
        if img is None:
            print(f"오류: 이미지 로드 실패 - {filepath}")
            return None
        
        print(f"✓ 이미지 로드 성공: {filepath}")
        return img
    
    @staticmethod
    def show_properties(img, name="Image"):
        """이미지 속성 출력"""
        if img is None:
            print("이미지가 없습니다.")
            return
        
        print(f"\n=== {name} 속성 ===")
        print(f"Shape: {img.shape}")
        
        if len(img.shape) == 2:
            height, width = img.shape
            print(f"크기: {width} x {height} (흑백)")
        else:
            height, width, channels = img.shape
            print(f"크기: {width} x {height}")
            print(f"채널: {channels}")
        
        print(f"데이터 타입: {img.dtype}")
        print(f"최소값: {img.min()}, 최대값: {img.max()}")
        print(f"총 픽셀 수: {img.size}")
        print(f"메모리 크기: {img.nbytes / 1024:.2f} KB")
    
    @staticmethod
    def save_image(img, filepath, quality=95):
        """이미지 저장"""
        if img is None:
            print("저장할 이미지가 없습니다.")
            return False
        
        try:
            if filepath.endswith('.jpg') or filepath.endswith('.jpeg'):
                cv2.imwrite(filepath, img, [cv2.IMWRITE_JPEG_QUALITY, quality])
            else:
                cv2.imwrite(filepath, img)
            print(f"✓ 이미지 저장 완료: {filepath}")
            return True
        except Exception as e:
            print(f"저장 실패: {str(e)}")
            return False
    
    @staticmethod
    def create_sample_images():
        """테스트용 샘플 이미지 생성"""
        # 1. 그라데이션 이미지
        gradient = np.zeros((400, 600, 3), dtype=np.uint8)
        for i in range(600):
            gradient[:, i] = [int(i * 255 / 600), 128, 200]
        cv2.imwrite('sample_gradient.jpg', gradient)
        
        # 2. 체크보드 패턴
        checkerboard = np.zeros((400, 600), dtype=np.uint8)
        square_size = 50
        for i in range(0, 400, square_size):
            for j in range(0, 600, square_size):
                if (i // square_size + j // square_size) % 2 == 0:
                    checkerboard[i:i+square_size, j:j+square_size] = 255
        cv2.imwrite('sample_checkerboard.jpg', checkerboard)
        
        # 3. 컬러 바
        colorbar = np.zeros((400, 600, 3), dtype=np.uint8)
        colorbar[:, 0:100] = [255, 0, 0]      # 파랑
        colorbar[:, 100:200] = [0, 255, 0]    # 초록
        colorbar[:, 200:300] = [0, 0, 255]    # 빨강
        colorbar[:, 300:400] = [255, 255, 0]  # 시안
        colorbar[:, 400:500] = [255, 0, 255]  # 마젠타
        colorbar[:, 500:600] = [0, 255, 255]  # 노랑
        cv2.imwrite('sample_colorbar.jpg', colorbar)
        
        print("샘플 이미지 3개 생성 완료!")
        print("  - sample_gradient.jpg")
        print("  - sample_checkerboard.jpg")
        print("  - sample_colorbar.jpg")


# 테스트 코드
if __name__ == "__main__":
    loader = ImageLoader()
    
    print("=== 이미지 로더 테스트 ===\n")
    
    # 1. 샘플 이미지 생성
    print("1. 샘플 이미지 생성")
    loader.create_sample_images()
    
    # 2. 이미지 로드 (컬러)
    print("\n2. 컬러로 로드")
    img_color = loader.load_image('sample_gradient.jpg', 'color')
    loader.show_properties(img_color, "그라데이션 (컬러)")
    
    # 3. 이미지 로드 (흑백)
    print("\n3. 흑백으로 로드")
    img_gray = loader.load_image('sample_gradient.jpg', 'gray')
    loader.show_properties(img_gray, "그라데이션 (흑백)")
    
    # 4. 다른 샘플들도 로드
    print("\n4. 다른 샘플 이미지들")
    img_check = loader.load_image('sample_checkerboard.jpg')
    loader.show_properties(img_check, "체크보드")
    
    img_color_bar = loader.load_image('sample_colorbar.jpg')
    loader.show_properties(img_color_bar, "컬러바")
    
    # 5. 이미지 저장 (품질 조절)
    print("\n5. 다양한 품질로 저장")
    loader.save_image(img_color, 'gradient_high_quality.jpg', quality=100)
    loader.save_image(img_color, 'gradient_low_quality.jpg', quality=10)
    
    # 파일 크기 비교
    size_high = os.path.getsize('gradient_high_quality.jpg') / 1024
    size_low = os.path.getsize('gradient_low_quality.jpg') / 1024
    print(f"\n품질 100: {size_high:.2f} KB")
    print(f"품질 10: {size_low:.2f} KB")
    print(f"압축률: {size_low / size_high * 100:.1f}%")
    
    print("\n이미지 로더 테스트 완료! ✅")