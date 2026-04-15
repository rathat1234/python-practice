# shape_classifier.py
import cv2
import numpy as np
import os

class ShapeClassifier:
    """도형 분류 클래스"""
    
    def __init__(self, image_path):
        self.image = cv2.imread(image_path)
        if self.image is None:
            raise ValueError(f"이미지를 불러올 수 없습니다: {image_path}")
        
        self.gray = cv2.cvtColor(self.image, cv2.COLOR_BGR2GRAY)
        print(f"이미지 로드: {image_path}")
    
    def get_contours(self, threshold_value=127):
        """윤곽선 검출"""
        _, binary = cv2.threshold(self.gray, threshold_value, 255, cv2.THRESH_BINARY)
        contours, _ = cv2.findContours(binary, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        return contours
    
    def classify_shape(self, contour):
        """도형 분류"""
        # 윤곽선 근사
        perimeter = cv2.arcLength(contour, closed=True)
        approx = cv2.approxPolyDP(contour, 0.04 * perimeter, closed=True)
        
        vertices = len(approx)
        
        # 면적
        area = cv2.contourArea(contour)
        
        # Circularity (원형도)
        circularity = 4 * np.pi * area / (perimeter * perimeter) if perimeter > 0 else 0
        
        # 분류
        shape_name = "Unknown"
        
        if vertices == 3:
            shape_name = "Triangle"
        
        elif vertices == 4:
            # 사각형인지 정사각형인지 판단
            x, y, w, h = cv2.boundingRect(approx)
            aspect_ratio = float(w) / h if h != 0 else 0
            
            if 0.95 <= aspect_ratio <= 1.05:
                shape_name = "Square"
            else:
                shape_name = "Rectangle"
        
        elif vertices == 5:
            shape_name = "Pentagon"
        
        elif vertices == 6:
            shape_name = "Hexagon"
        
        elif vertices > 6:
            # 원형도로 원 판단
            if circularity > 0.8:
                shape_name = "Circle"
            else:
                shape_name = f"Polygon-{vertices}"
        
        return shape_name, vertices, circularity, approx
    
    def detect_and_classify(self, min_area=500):
        """모든 도형 검출 및 분류"""
        contours = self.get_contours()
        result = self.image.copy()
        
        shapes_found = {}
        
        for i, cnt in enumerate(contours):
            area = cv2.contourArea(cnt)
            if area < min_area:
                continue
            
            # 분류
            shape_name, vertices, circularity, approx = self.classify_shape(cnt)
            
            # 통계
            if shape_name not in shapes_found:
                shapes_found[shape_name] = 0
            shapes_found[shape_name] += 1
            
            # 윤곽선 그리기
            color = self.get_shape_color(shape_name)
            cv2.drawContours(result, [cnt], -1, color, 3)
            
            # 근사 점 표시
            for point in approx:
                cv2.circle(result, tuple(point[0]), 5, (0, 0, 255), -1)
            
            # 중심점
            M = cv2.moments(cnt)
            if M['m00'] != 0:
                cx = int(M['m10'] / M['m00'])
                cy = int(M['m01'] / M['m00'])
            else:
                cx, cy = 0, 0
            
            # 라벨
            label = f"{shape_name}"
            cv2.putText(result, label, (cx - 50, cy - 10),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
            
            # 상세 정보
            info = f"V:{vertices} C:{circularity:.2f}"
            cv2.putText(result, info, (cx - 50, cy + 20),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.4, (200, 200, 200), 1)
        
        return result, shapes_found
    
    def get_shape_color(self, shape_name):
        """도형별 색상"""
        colors = {
            "Triangle": (0, 255, 0),      # 초록
            "Square": (255, 0, 0),        # 파랑
            "Rectangle": (0, 165, 255),   # 주황
            "Pentagon": (255, 0, 255),    # 마젠타
            "Hexagon": (255, 255, 0),     # 시안
            "Circle": (0, 0, 255),        # 빨강
        }
        return colors.get(shape_name, (255, 255, 255))
    
    @staticmethod
    def create_test_shapes_diverse():
        """다양한 도형 테스트 이미지"""
        canvas = np.zeros((600, 800, 3), dtype=np.uint8)
        
        # 삼각형 (정삼각형)
        tri1 = np.array([[100, 150], [200, 150], [150, 70]], dtype=np.int32)
        cv2.fillPoly(canvas, [tri1], (255, 255, 255))
        
        # 삼각형 (이등변)
        tri2 = np.array([[250, 100], [350, 100], [300, 180]], dtype=np.int32)
        cv2.fillPoly(canvas, [tri2], (255, 255, 255))
        
        # 정사각형
        cv2.rectangle(canvas, (100, 250), (200, 350), (255, 255, 255), -1)
        
        # 직사각형
        cv2.rectangle(canvas, (250, 240), (400, 320), (255, 255, 255), -1)
        
        # 오각형
        pent = np.array([
            [500, 100], [570, 140], [540, 210],
            [460, 210], [430, 140]
        ], dtype=np.int32)
        cv2.fillPoly(canvas, [pent], (255, 255, 255))
        
        # 육각형
        hex = np.array([
            [650, 100], [720, 130], [720, 180],
            [650, 210], [580, 180], [580, 130]
        ], dtype=np.int32)
        cv2.fillPoly(canvas, [hex], (255, 255, 255))
        
        # 원 (큰 것)
        cv2.circle(canvas, (150, 470), 70, (255, 255, 255), -1)
        
        # 원 (작은 것)
        cv2.circle(canvas, (350, 450), 50, (255, 255, 255), -1)
        
        # 타원 (원과 구별)
        cv2.ellipse(canvas, (550, 450), (80, 50), 0, 0, 360, (255, 255, 255), -1)
        
        cv2.imwrite('test_shapes_diverse.jpg', canvas)
        print("다양한 도형 테스트 이미지 생성: test_shapes_diverse.jpg")
        
        return canvas


# 테스트 코드
if __name__ == "__main__":
    print("=== 도형 분류기 테스트 ===\n")
    
    # 1. 테스트 이미지 생성
    print("1. 다양한 도형 생성")
    ShapeClassifier.create_test_shapes_diverse()
    
    # 2. 도형 분류
    print("\n2. 도형 검출 및 분류")
    classifier = ShapeClassifier('test_shapes_diverse.jpg')
    
    classified, shapes_found = classifier.detect_and_classify(min_area=500)
    cv2.imwrite('shapes_classified.jpg', classified)
    
    # 3. 통계 출력
    print("\n=== 검출된 도형 통계 ===")
    for shape, count in sorted(shapes_found.items()):
        print(f"{shape}: {count}개")
    
    # 4. 개별 도형 상세 분석
    print("\n4. 개별 도형 상세 분석")
    contours = classifier.get_contours()
    
    for i, cnt in enumerate(contours):
        area = cv2.contourArea(cnt)
        if area < 500:
            continue
        
        shape_name, vertices, circularity, approx = classifier.classify_shape(cnt)
        
        print(f"\n도형 #{i}:")
        print(f"  분류: {shape_name}")
        print(f"  꼭짓점: {vertices}개")
        print(f"  원형도: {circularity:.3f}")
        print(f"  면적: {area:.2f}")
    
    # 5. 기존 도형으로도 테스트
    if os.path.exists('test_shapes.jpg'):
        print("\n5. 기본 도형 분류 테스트")
        classifier2 = ShapeClassifier('test_shapes.jpg')
        classified2, shapes_found2 = classifier2.detect_and_classify(min_area=1000)
        cv2.imwrite('shapes_basic_classified.jpg', classified2)
        
        print("\n기본 도형 통계:")
        for shape, count in sorted(shapes_found2.items()):
            print(f"{shape}: {count}개")
    
    print("\n도형 분류 테스트 완료! ✅")