# color_converter.py
import cv2
import numpy as np
import os

class ColorConverter:
    """색상 공간 변환 클래스"""
    
    def __init__(self, image_path):
        self.original = cv2.imread(image_path)
        if self.original is None:
            raise ValueError(f"이미지를 불러올 수 없습니다: {image_path}")
        self.image_name = os.path.splitext(os.path.basename(image_path))[0]
    
    def to_rgb(self):
        """BGR → RGB 변환"""
        rgb = cv2.cvtColor(self.original, cv2.COLOR_BGR2RGB)
        return rgb
    
    def to_grayscale(self):
        """BGR → Grayscale 변환"""
        gray = cv2.cvtColor(self.original, cv2.COLOR_BGR2GRAY)
        return gray
    
    def to_hsv(self):
        """BGR → HSV 변환"""
        hsv = cv2.cvtColor(self.original, cv2.COLOR_BGR2HSV)
        return hsv
    
    def split_channels(self):
        """BGR 채널 분리"""
        b, g, r = cv2.split(self.original)
        return b, g, r
    
    def convert_all(self, save=True):
        """모든 색상 공간으로 변환"""
        results = {}
        
        # 1. RGB
        print("BGR → RGB 변환 중...")
        rgb = self.to_rgb()
        # OpenCV는 BGR로 저장하므로 다시 BGR로 변환해서 저장
        results['rgb'] = cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR)
        
        # 2. Grayscale
        print("BGR → Grayscale 변환 중...")
        results['grayscale'] = self.to_grayscale()
        
        # 3. HSV
        print("BGR → HSV 변환 중...")
        results['hsv'] = self.to_hsv()
        
        # 4. 채널 분리
        print("BGR 채널 분리 중...")
        b, g, r = self.split_channels()
        results['channel_b'] = b
        results['channel_g'] = g
        results['channel_r'] = r
        
        # 저장
        if save:
            self.save_results(results)
        
        return results
    
    def save_results(self, results):
        """결과 저장"""
        output_dir = "color_converted"
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
        
        for name, img in results.items():
            filename = f"{output_dir}/{self.image_name}_{name}.jpg"
            cv2.imwrite(filename, img)
            print(f"  ✓ 저장: {filename}")
    
    def compare_color_spaces(self):
        """색상 공간 비교 정보"""
        gray = self.to_grayscale()
        hsv = self.to_hsv()
        
        print("\n=== 색상 공간 비교 ===")
        print(f"원본 (BGR): {self.original.shape} - {self.original.dtype}")
        print(f"  - 채널 수: 3 (Blue, Green, Red)")
        print(f"  - 범위: 각 채널 0~255")
        
        print(f"\nGrayscale: {gray.shape} - {gray.dtype}")
        print(f"  - 채널 수: 1")
        print(f"  - 범위: 0~255 (0=검정, 255=흰색)")
        
        print(f"\nHSV: {hsv.shape} - {hsv.dtype}")
        print(f"  - 채널 수: 3 (Hue, Saturation, Value)")
        print(f"  - H 범위: 0~179 (색상)")
        print(f"  - S 범위: 0~255 (채도)")
        print(f"  - V 범위: 0~255 (명도)")
    
    @staticmethod
    def create_color_wheel():
        """HSV 색상 휠 생성"""
        # HSV 색상 휠
        hsv = np.zeros((400, 400, 3), dtype=np.uint8)
        
        center_y, center_x = 200, 200
        radius = 180
        
        for y in range(400):
            for x in range(400):
                dx = x - center_x
                dy = y - center_y
                dist = np.sqrt(dx**2 + dy**2)
                
                if dist <= radius:
                    # 각도 계산 (0~360도를 0~179로 변환)
                    angle = np.arctan2(dy, dx)
                    hue = int((angle + np.pi) / (2 * np.pi) * 179)
                    
                    # 거리에 따른 채도
                    saturation = int(dist / radius * 255)
                    
                    hsv[y, x] = [hue, saturation, 255]
        
        # HSV → BGR 변환
        bgr = cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)
        cv2.imwrite('color_wheel_hsv.jpg', bgr)
        print("HSV 색상 휠 생성: color_wheel_hsv.jpg")


# 테스트 코드
if __name__ == "__main__":
    print("=== 색상 변환기 테스트 ===\n")
    
    # 1. HSV 색상 휠 생성
    print("1. HSV 색상 휠 생성")
    ColorConverter.create_color_wheel()
    
    # 2. 샘플 이미지가 없으면 생성
    if not os.path.exists('sample_colorbar.jpg'):
        print("\n샘플 이미지 생성 중...")
        from image_loader import ImageLoader
        ImageLoader.create_sample_images()
    
    # 3. 색상 변환
    print("\n2. 색상 공간 변환")
    converter = ColorConverter('sample_colorbar.jpg')
    
    # 비교 정보 출력
    converter.compare_color_spaces()
    
    # 모든 변환 실행
    print("\n3. 모든 색상 공간으로 변환 및 저장")
    results = converter.convert_all(save=True)
    
    print("\n4. 채널별 분석")
    b, g, r = converter.split_channels()
    print(f"Blue 채널 - 평균: {b.mean():.2f}, 최소: {b.min()}, 최대: {b.max()}")
    print(f"Green 채널 - 평균: {g.mean():.2f}, 최소: {g.min()}, 최대: {g.max()}")
    print(f"Red 채널 - 평균: {r.mean():.2f}, 최소: {r.min()}, 최대: {r.max()}")
    
    print("\n색상 변환 테스트 완료! ✅")
    print("'color_converted' 폴더에서 결과를 확인하세요.")