# shape_detector_app.py
import cv2
import numpy as np
import sys

class ShapeDetectorApp:
    """종합 도형 검출 애플리케이션"""
    
    def __init__(self):
        self.image = None
        self.gray = None
        self.contours = None
    
    def load(self, image_path):
        """이미지 로드"""
        self.image = cv2.imread(image_path)
        if self.image is None:
            print(f"오류: 이미지를 불러올 수 없습니다 - {image_path}")
            return False
        
        self.gray = cv2.cvtColor(self.image, cv2.COLOR_BGR2GRAY)
        print(f"\n✓ 이미지 로드: {image_path}")
        h, w = self.image.shape[:2]
        print(f"크기: {w} x {h}")
        return True
    
    def detect_shapes(self, threshold_value=127, min_area=500):
        """도형 검출"""
        # 이진화
        _, binary = cv2.threshold(self.gray, threshold_value, 255, cv2.THRESH_BINARY)
        
        # 윤곽선 검출
        contours, _ = cv2.findContours(binary, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        # 면적 필터링
        self.contours = [cnt for cnt in contours if cv2.contourArea(cnt) >= min_area]
        
        print(f"✓ 검출된 도형: {len(self.contours)}개")
        return self.contours
    
    def classify_shape(self, contour):
        """도형 분류"""
        perimeter = cv2.arcLength(contour, closed=True)
        approx = cv2.approxPolyDP(contour, 0.04 * perimeter, closed=True)
        vertices = len(approx)
        
        area = cv2.contourArea(contour)
        circularity = 4 * np.pi * area / (perimeter * perimeter) if perimeter > 0 else 0
        
        if vertices == 3:
            return "Triangle", (0, 255, 0)
        elif vertices == 4:
            x, y, w, h = cv2.boundingRect(approx)
            ratio = float(w) / h if h != 0 else 0
            if 0.95 <= ratio <= 1.05:
                return "Square", (255, 0, 0)
            else:
                return "Rectangle", (0, 165, 255)
        elif vertices == 5:
            return "Pentagon", (255, 0, 255)
        elif vertices == 6:
            return "Hexagon", (255, 255, 0)
        elif circularity > 0.8:
            return "Circle", (0, 0, 255)
        else:
            return f"Polygon-{vertices}", (255, 255, 255)
    
    def get_features(self, contour):
        """특징 추출"""
        features = {}
        
        # 기본
        features['area'] = cv2.contourArea(contour)
        features['perimeter'] = cv2.arcLength(contour, closed=True)
        
        # 중심
        M = cv2.moments(contour)
        if M['m00'] != 0:
            cx = int(M['m10'] / M['m00'])
            cy = int(M['m01'] / M['m00'])
        else:
            cx, cy = 0, 0
        features['center'] = (cx, cy)
        
        # 바운딩
        x, y, w, h = cv2.boundingRect(contour)
        features['bbox'] = (x, y, w, h)
        
        # 회전 박스
        rect = cv2.minAreaRect(contour)
        features['min_rect'] = rect
        features['angle'] = rect[2]
        
        return features
    
    def analyze_all(self, show_details=True):
        """모든 도형 분석"""
        if self.contours is None:
            print("먼저 detect_shapes()를 실행하세요.")
            return None
        
        result = self.image.copy()
        stats = {}
        
        for i, cnt in enumerate(self.contours):
            # 분류
            shape_name, color = self.classify_shape(cnt)
            
            # 특징
            features = self.get_features(cnt)
            
            # 통계
            if shape_name not in stats:
                stats[shape_name] = 0
            stats[shape_name] += 1
            
            # 그리기
            cv2.drawContours(result, [cnt], -1, color, 3)
            
            # 정보 표시
            cx, cy = features['center']
            
            if show_details:
                # 중심점
                cv2.circle(result, (cx, cy), 5, (0, 0, 255), -1)
                
                # 라벨
                label = f"{shape_name}"
                cv2.putText(result, label, (cx - 60, cy - 15),
                           cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
                
                # 면적
                area_text = f"A:{int(features['area'])}"
                cv2.putText(result, area_text, (cx - 60, cy + 15),
                           cv2.FONT_HERSHEY_SIMPLEX, 0.5, (200, 200, 200), 1)
                
                # 바운딩 박스
                x, y, w, h = features['bbox']
                cv2.rectangle(result, (x, y), (x+w, y+h), (255, 255, 255), 1)
        
        return result, stats
    
    def show_statistics(self, stats):
        """통계 출력"""
        print("\n=== 검출 통계 ===")
        total = sum(stats.values())
        print(f"총 도형: {total}개\n")
        
        for shape, count in sorted(stats.items()):
            percentage = (count / total) * 100 if total > 0 else 0
            print(f"{shape:15s}: {count:2d}개 ({percentage:5.1f}%)")
    
    def save_result(self, result, output_path):
        """결과 저장"""
        cv2.imwrite(output_path, result)
        print(f"\n✓ 결과 저장: {output_path}")


# 테스트 코드
if __name__ == "__main__":
    print("=== 도형 검출 애플리케이션 ===")
    
    # 명령행 인자
    if len(sys.argv) > 1:
        image_path = sys.argv[1]
    else:
        image_path = 'test_shapes_diverse.jpg'
        print(f"\n기본 파일 사용: {image_path}")
        print("사용법: python shape_detector_app.py [이미지파일]\n")
    
    # 앱 실행
    app = ShapeDetectorApp()
    
    if not app.load(image_path):
        sys.exit(1)
    
    # 도형 검출
    app.detect_shapes(threshold_value=127, min_area=500)
    
    # 분석
    result, stats = app.analyze_all(show_details=True)
    
    # 통계 출력
    app.show_statistics(stats)
    
    # 저장
    app.save_result(result, 'shape_detection_result.jpg')
    
    print("\n도형 검출 완료! ✅")