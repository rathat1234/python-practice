# color_detector.py
import cv2
import numpy as np

class ColorDetector:
    """색상 기반 객체 검출 클래스"""
    
    # 주요 색상 HSV 범위 (OpenCV 기준)
    COLOR_RANGES = {
        'red1': {'lower': np.array([0, 100, 100]), 'upper': np.array([10, 255, 255])},
        'red2': {'lower': np.array([170, 100, 100]), 'upper': np.array([179, 255, 255])},
        'orange': {'lower': np.array([11, 100, 100]), 'upper': np.array([25, 255, 255])},
        'yellow': {'lower': np.array([26, 100, 100]), 'upper': np.array([35, 255, 255])},
        'green': {'lower': np.array([36, 100, 100]), 'upper': np.array([85, 255, 255])},
        'cyan': {'lower': np.array([86, 100, 100]), 'upper': np.array([99, 255, 255])},
        'blue': {'lower': np.array([100, 100, 100]), 'upper': np.array([130, 255, 255])},
        'purple': {'lower': np.array([131, 100, 100]), 'upper': np.array([160, 255, 255])},
        'magenta': {'lower': np.array([161, 100, 100]), 'upper': np.array([169, 255, 255])},
    }
    
    def __init__(self, image_path):
        self.image = cv2.imread(image_path)
        if self.image is None:
            raise ValueError(f"이미지를 불러올 수 없습니다: {image_path}")
        self.hsv = cv2.cvtColor(self.image, cv2.COLOR_BGR2HSV)
    
    def detect_color(self, color_name):
        """특정 색상 검출"""
        if color_name not in self.COLOR_RANGES:
            print(f"지원하지 않는 색상: {color_name}")
            print(f"사용 가능: {list(self.COLOR_RANGES.keys())}")
            return None
        
        range_info = self.COLOR_RANGES[color_name]
        mask = cv2.inRange(self.hsv, range_info['lower'], range_info['upper'])
        
        # 빨강은 특별 처리 (0~10, 170~179 두 범위)
        if color_name == 'red1':
            mask2 = cv2.inRange(self.hsv, 
                               self.COLOR_RANGES['red2']['lower'],
                               self.COLOR_RANGES['red2']['upper'])
            mask = cv2.bitwise_or(mask, mask2)
        
        # 마스크 적용
        result = cv2.bitwise_and(self.image, self.image, mask=mask)
        
        return mask, result
    
    def detect_custom_range(self, h_min, h_max, s_min=100, s_max=255, v_min=100, v_max=255):
        """사용자 정의 HSV 범위로 검출"""
        lower = np.array([h_min, s_min, v_min])
        upper = np.array([h_max, s_max, v_max])
        
        mask = cv2.inRange(self.hsv, lower, upper)
        result = cv2.bitwise_and(self.image, self.image, mask=mask)
        
        return mask, result
    
    def detect_all_colors(self):
        """모든 주요 색상 검출"""
        results = {}
        
        # red는 red1만 처리 (red2는 red1에 포함됨)
        colors_to_check = [c for c in self.COLOR_RANGES.keys() if c != 'red2']
        
        for color in colors_to_check:
            mask, result = self.detect_color(color)
            if mask is not None:
                # 검출된 픽셀 개수
                pixel_count = cv2.countNonZero(mask)
                results[color] = {
                    'mask': mask,
                    'result': result,
                    'pixels': pixel_count
                }
        
        return results
    
    def get_dominant_colors(self, top_n=3):
        """가장 많이 검출된 색상 찾기"""
        results = self.detect_all_colors()
        
        # 픽셀 수로 정렬
        sorted_colors = sorted(results.items(), 
                              key=lambda x: x[1]['pixels'], 
                              reverse=True)
        
        print(f"\n=== 검출된 색상 순위 (Top {top_n}) ===")
        for i, (color, info) in enumerate(sorted_colors[:top_n], 1):
            percentage = (info['pixels'] / self.image.size) * 100
            print(f"{i}. {color.upper()}: {info['pixels']:,} pixels ({percentage:.2f}%)")
        
        return sorted_colors[:top_n]
    
    def create_color_palette(self):
        """이미지의 색상 팔레트 생성"""
        # 8x8 그리드로 주요 색상 표시
        palette = np.zeros((400, 800, 3), dtype=np.uint8)
        
        colors_to_show = ['red1', 'orange', 'yellow', 'green', 
                         'cyan', 'blue', 'purple', 'magenta']
        
        for i, color in enumerate(colors_to_show):
            x = (i % 4) * 200
            y = (i // 4) * 200
            
            mask, _ = self.detect_color(color)
            pixel_count = cv2.countNonZero(mask)
            
            # 색상 샘플 그리기
            if pixel_count > 0:
                # 검출된 영역의 평균 색상
                mean_color = cv2.mean(self.image, mask=mask)[:3]
                palette[y:y+180, x:x+180] = mean_color
            else:
                # 검출 안 되면 회색
                palette[y:y+180, x:x+180] = [100, 100, 100]
            
            # 텍스트 추가
            cv2.putText(palette, color.upper(), (x+10, y+195),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
            cv2.putText(palette, f"{pixel_count}", (x+10, y+195+20),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.4, (200, 200, 200), 1)
        
        return palette
    
    @staticmethod
    def create_hsv_picker():
        """HSV 색상 선택 도구 (테스트용 컬러바)"""
        # Hue 바 (0~179)
        hue_bar = np.zeros((100, 360, 3), dtype=np.uint8)
        for h in range(360):
            # OpenCV HSV: H는 0~179
            opencv_h = int(h / 2)
            hue_bar[:, h] = [opencv_h, 255, 255]
        hue_bar_bgr = cv2.cvtColor(hue_bar, cv2.COLOR_HSV2BGR)
        
        # Saturation 바
        sat_bar = np.zeros((100, 256, 3), dtype=np.uint8)
        for s in range(256):
            sat_bar[:, s] = [90, s, 255]  # Hue=90 (녹색)
        sat_bar_bgr = cv2.cvtColor(sat_bar, cv2.COLOR_HSV2BGR)
        
        # Value 바
        val_bar = np.zeros((100, 256, 3), dtype=np.uint8)
        for v in range(256):
            val_bar[:, v] = [90, 255, v]  # Hue=90, Saturation=255
        val_bar_bgr = cv2.cvtColor(val_bar, cv2.COLOR_HSV2BGR)
        
        # 합치기
        combined = np.vstack([
            cv2.resize(hue_bar_bgr, (720, 80)),
            cv2.resize(sat_bar_bgr, (720, 80)),
            cv2.resize(val_bar_bgr, (720, 80))
        ])
        
        # 라벨 추가
        cv2.putText(combined, "HUE (0-179)", (10, 30),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        cv2.putText(combined, "SATURATION (0-255)", (10, 110),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        cv2.putText(combined, "VALUE (0-255)", (10, 190),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        
        cv2.imwrite('hsv_picker.jpg', combined)
        print("HSV 색상 선택 도구 생성: hsv_picker.jpg")


# 테스트 코드
if __name__ == "__main__":
    print("=== 색상 검출기 테스트 ===\n")
    
    # 1. HSV 색상 선택 도구 생성
    print("1. HSV 색상 선택 도구 생성")
    ColorDetector.create_hsv_picker()
    
    # 2. 테스트 이미지 생성 (여러 색상 포함)
    print("\n2. 테스트 이미지 생성")
    test_img = np.zeros((400, 600, 3), dtype=np.uint8)
    
    # 색상 블록들
    colors_bgr = [
        ([0, 0, 255], "RED"),      # 빨강
        ([0, 165, 255], "ORANGE"), # 주황
        ([0, 255, 255], "YELLOW"), # 노랑
        ([0, 255, 0], "GREEN"),    # 초록
        ([255, 255, 0], "CYAN"),   # 시안
        ([255, 0, 0], "BLUE"),     # 파랑
        ([255, 0, 255], "MAGENTA"),# 마젠타
        ([128, 0, 128], "PURPLE"), # 보라
    ]
    
    for i, (color, name) in enumerate(colors_bgr):
        x1 = (i % 4) * 150
        y1 = (i // 4) * 200
        cv2.rectangle(test_img, (x1, y1), (x1+140, y1+180), color, -1)
        cv2.putText(test_img, name, (x1+10, y1+100),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 2)
    
    cv2.imwrite('color_test.jpg', test_img)
    print("테스트 이미지 생성: color_test.jpg")
    
    # 3. 색상 검출
    print("\n3. 색상 검출 테스트")
    detector = ColorDetector('color_test.jpg')
    
    # 개별 색상 검출
    print("\n개별 색상 검출:")
    for color in ['red1', 'blue', 'green', 'yellow']:
        mask, result = detector.detect_color(color)
        if mask is not None:
            cv2.imwrite(f'detected_{color}.jpg', result)
            cv2.imwrite(f'mask_{color}.jpg', mask)
            pixels = cv2.countNonZero(mask)
            print(f"  {color.upper()}: {pixels:,} pixels 검출")
    
    # 4. 모든 색상 순위
    print("\n4. 색상 순위 분석")
    top_colors = detector.get_dominant_colors(top_n=5)
    
    # 5. 색상 팔레트
    print("\n5. 색상 팔레트 생성")
    palette = detector.create_color_palette()
    cv2.imwrite('color_palette.jpg', palette)
    print("색상 팔레트 저장: color_palette.jpg")
    
    # 6. 사용자 정의 범위 검출
    print("\n6. 사용자 정의 범위 (파란색 계열)")
    mask_custom, result_custom = detector.detect_custom_range(
        h_min=100, h_max=130,  # 파란색 범위
        s_min=50, v_min=50
    )
    cv2.imwrite('detected_custom_blue.jpg', result_custom)
    
    print("\n색상 검출 테스트 완료! ✅")