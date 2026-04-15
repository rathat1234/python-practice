# contour_features.py
import cv2
import numpy as np
import os

class ContourFeatures:
    """윤곽선 특징 분석 클래스"""
    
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
    
    def bounding_rect(self, contour):
        """일반 바운딩 박스"""
        x, y, w, h = cv2.boundingRect(contour)
        return x, y, w, h
    
    def min_area_rect(self, contour):
        """회전된 바운딩 박스 (최소 면적)"""
        rect = cv2.minAreaRect(contour)
        box = cv2.boxPoints(rect)
        box = box.astype(np.int32)
        return rect, box
    
    def min_enclosing_circle(self, contour):
        """최소 외접원"""
        (x, y), radius = cv2.minEnclosingCircle(contour)
        center = (int(x), int(y))
        radius = int(radius)
        return center, radius
    
    def fit_ellipse(self, contour):
        """최소 외접 타원"""
        if len(contour) >= 5:  # 최소 5개 점 필요
            ellipse = cv2.fitEllipse(contour)
            return ellipse
        return None
    
    def convex_hull(self, contour):
        """볼록 껍질"""
        hull = cv2.convexHull(contour)
        return hull
    
    def get_moments(self, contour):
        """모멘트 계산"""
        M = cv2.moments(contour)
        
        # 중심점
        if M['m00'] != 0:
            cx = int(M['m10'] / M['m00'])
            cy = int(M['m01'] / M['m00'])
        else:
            cx, cy = 0, 0
        
        return M, (cx, cy)
    
    def get_all_features(self, contour):
        """모든 특징 계산"""
        features = {}
        
        # 기본 속성
        features['area'] = cv2.contourArea(contour)
        features['perimeter'] = cv2.arcLength(contour, closed=True)
        
        # 모멘트 및 중심
        M, center = self.get_moments(contour)
        features['center'] = center
        
        # 바운딩 박스
        x, y, w, h = self.bounding_rect(contour)
        features['bbox'] = (x, y, w, h)
        features['aspect_ratio'] = float(w) / h if h != 0 else 0
        
        # 회전 박스
        rect, box = self.min_area_rect(contour)
        features['min_rect'] = rect
        features['min_rect_box'] = box
        
        # 원
        center_circle, radius = self.min_enclosing_circle(contour)
        features['enclosing_circle'] = (center_circle, radius)
        
        # Extent (윤곽선 면적 / 바운딩 박스 면적)
        bbox_area = w * h
        features['extent'] = features['area'] / bbox_area if bbox_area != 0 else 0
        
        # Solidity (윤곽선 면적 / 볼록 껍질 면적)
        hull = self.convex_hull(contour)
        hull_area = cv2.contourArea(hull)
        features['solidity'] = features['area'] / hull_area if hull_area != 0 else 0
        
        # 타원
        if len(contour) >= 5:
            features['ellipse'] = self.fit_ellipse(contour)
        else:
            features['ellipse'] = None
        
        return features
    
    def draw_all_boundings(self, contours, min_area=500):
        """모든 바운딩 그리기"""
        result = self.image.copy()
        
        for cnt in contours:
            area = cv2.contourArea(cnt)
            if area < min_area:
                continue
            
            # 1. 원본 윤곽선 (초록)
            cv2.drawContours(result, [cnt], -1, (0, 255, 0), 2)
            
            # 2. 일반 바운딩 박스 (파랑)
            x, y, w, h = self.bounding_rect(cnt)
            cv2.rectangle(result, (x, y), (x+w, y+h), (255, 0, 0), 2)
            
            # 3. 회전 바운딩 박스 (빨강)
            rect, box = self.min_area_rect(cnt)
            cv2.drawContours(result, [box], 0, (0, 0, 255), 2)
            
            # 4. 최소 외접원 (시안)
            center, radius = self.min_enclosing_circle(cnt)
            cv2.circle(result, center, radius, (255, 255, 0), 2)
            
            # 5. 타원 (마젠타)
            if len(cnt) >= 5:
                ellipse = self.fit_ellipse(cnt)
                cv2.ellipse(result, ellipse, (255, 0, 255), 2)
            
            # 6. 볼록 껍질 (주황)
            hull = self.convex_hull(cnt)
            cv2.drawContours(result, [hull], -1, (0, 165, 255), 2)
        
        return result
    
    def draw_features_info(self, contours, min_area=500):
        """특징 정보 표시"""
        result = self.image.copy()
        
        for i, cnt in enumerate(contours):
            area = cv2.contourArea(cnt)
            if area < min_area:
                continue
            
            # 특징 계산
            features = self.get_all_features(cnt)
            
            # 윤곽선
            cv2.drawContours(result, [cnt], -1, (0, 255, 0), 2)
            
            # 중심점
            cx, cy = features['center']
            cv2.circle(result, (cx, cy), 5, (0, 0, 255), -1)
            
            # 정보 텍스트
            y_offset = 0
            texts = [
                f"#{i}",
                f"Area: {int(features['area'])}",
                f"Peri: {int(features['perimeter'])}",
                f"Ratio: {features['aspect_ratio']:.2f}",
                f"Extent: {features['extent']:.2f}",
                f"Solidity: {features['solidity']:.2f}"
            ]
            
            for text in texts:
                cv2.putText(result, text, (cx + 10, cy + y_offset),
                           cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)
                y_offset += 15
        
        return result
    
    def compare_bounding_methods(self, contour):
        """바운딩 방법 비교"""
        features = self.get_all_features(contour)
        
        print("\n=== 바운딩 방법 비교 ===")
        print(f"윤곽선 면적: {features['area']:.2f}")
        
        # 일반 바운딩 박스
        x, y, w, h = features['bbox']
        bbox_area = w * h
        print(f"\n1. 일반 바운딩 박스:")
        print(f"   크기: {w} x {h}")
        print(f"   면적: {bbox_area}")
        print(f"   효율: {features['area']/bbox_area*100:.1f}%")
        
        # 회전 바운딩 박스
        rect = features['min_rect']
        min_w, min_h = rect[1]
        min_area = min_w * min_h
        print(f"\n2. 회전 바운딩 박스:")
        print(f"   크기: {min_w:.1f} x {min_h:.1f}")
        print(f"   면적: {min_area:.2f}")
        print(f"   효율: {features['area']/min_area*100:.1f}%")
        print(f"   각도: {rect[2]:.1f}도")
        
        # 외접원
        center, radius = features['enclosing_circle']
        circle_area = np.pi * radius * radius
        print(f"\n3. 최소 외접원:")
        print(f"   반지름: {radius}")
        print(f"   면적: {circle_area:.2f}")
        print(f"   효율: {features['area']/circle_area*100:.1f}%")
    
    @staticmethod
    def create_test_rotated_shapes():
        """회전된 도형 테스트 이미지"""
        canvas = np.zeros((600, 800, 3), dtype=np.uint8)
        
        # 회전된 사각형
        center1 = (150, 150)
        size1 = (120, 60)
        angle1 = 30
        rect1 = (center1, size1, angle1)
        box1 = cv2.boxPoints(rect1)
        box1 = box1.astype(np.int32)
        cv2.fillPoly(canvas, [box1], (255, 255, 255))
        
        # 회전된 타원
        center2 = (400, 150)
        axes2 = (100, 50)
        angle2 = -45
        cv2.ellipse(canvas, center2, axes2, angle2, 0, 360, (255, 255, 255), -1)
        
        # 불규칙 다각형
        polygon = np.array([
            [150, 350], [250, 320], [280, 380],
            [240, 450], [160, 430], [120, 380]
        ], dtype=np.int32)
        cv2.fillPoly(canvas, [polygon], (255, 255, 255))
        
        # 별 모양
        star = np.array([
            [550, 300], [580, 370], [650, 380],
            [600, 430], [620, 500], [550, 460],
            [480, 500], [500, 430], [450, 380],
            [520, 370]
        ], dtype=np.int32)
        cv2.fillPoly(canvas, [star], (255, 255, 255))
        
        cv2.imwrite('test_rotated_shapes.jpg', canvas)
        print("회전 도형 테스트 이미지 생성: test_rotated_shapes.jpg")
        
        return canvas


# 테스트 코드
if __name__ == "__main__":
    print("=== 윤곽선 특징 분석 테스트 ===\n")
    
    # 1. 테스트 이미지 생성
    print("1. 회전 도형 생성")
    ContourFeatures.create_test_rotated_shapes()
    
    # 2. 특징 분석기 생성
    print("\n2. 윤곽선 검출")
    features = ContourFeatures('test_rotated_shapes.jpg')
    contours = features.get_contours(threshold_value=127)
    
    # 3. 모든 바운딩 그리기
    print("\n3. 모든 바운딩 방법 시각화")
    all_boundings = features.draw_all_boundings(contours, min_area=500)
    cv2.imwrite('features_all_boundings.jpg', all_boundings)
    
    # 4. 개별 바운딩 방법
    print("\n4. 개별 바운딩 방법")
    
    for i, cnt in enumerate(contours):
        area = cv2.contourArea(cnt)
        if area < 500:
            continue
        
        result = features.image.copy()
        
        # 윤곽선
        cv2.drawContours(result, [cnt], -1, (0, 255, 0), 2)
        
        # 일반 박스
        x, y, w, h = features.bounding_rect(cnt)
        cv2.rectangle(result, (x, y), (x+w, y+h), (255, 0, 0), 2)
        cv2.imwrite(f'features_bbox_{i}.jpg', result)
        
        # 회전 박스
        result2 = features.image.copy()
        cv2.drawContours(result2, [cnt], -1, (0, 255, 0), 2)
        rect, box = features.min_area_rect(cnt)
        cv2.drawContours(result2, [box], 0, (0, 0, 255), 2)
        cv2.imwrite(f'features_rotated_bbox_{i}.jpg', result2)
        
        # 외접원
        result3 = features.image.copy()
        cv2.drawContours(result3, [cnt], -1, (0, 255, 0), 2)
        center, radius = features.min_enclosing_circle(cnt)
        cv2.circle(result3, center, radius, (255, 255, 0), 2)
        cv2.imwrite(f'features_circle_{i}.jpg', result3)
        
        # 타원
        if len(cnt) >= 5:
            result4 = features.image.copy()
            cv2.drawContours(result4, [cnt], -1, (0, 255, 0), 2)
            ellipse = features.fit_ellipse(cnt)
            cv2.ellipse(result4, ellipse, (255, 0, 255), 2)
            cv2.imwrite(f'features_ellipse_{i}.jpg', result4)
        
        # 볼록 껍질
        result5 = features.image.copy()
        cv2.drawContours(result5, [cnt], -1, (0, 255, 0), 2)
        hull = features.convex_hull(cnt)
        cv2.drawContours(result5, [hull], -1, (0, 165, 255), 2)
        cv2.imwrite(f'features_hull_{i}.jpg', result5)
    
    # 5. 특징 정보 표시
    print("\n5. 특징 정보 표시")
    info_image = features.draw_features_info(contours, min_area=500)
    cv2.imwrite('features_info.jpg', info_image)
    
    # 6. 모든 특징 계산 및 출력
    print("\n6. 상세 특징 분석")
    for i, cnt in enumerate(contours):
        area = cv2.contourArea(cnt)
        if area < 500:
            continue
        
        print(f"\n=== 윤곽선 #{i} ===")
        feat = features.get_all_features(cnt)
        
        print(f"면적: {feat['area']:.2f}")
        print(f"둘레: {feat['perimeter']:.2f}")
        print(f"중심: {feat['center']}")
        print(f"가로세로 비율: {feat['aspect_ratio']:.2f}")
        print(f"Extent: {feat['extent']:.2f}")
        print(f"Solidity: {feat['solidity']:.2f}")
    
    # 7. 바운딩 방법 비교
    print("\n7. 바운딩 방법 효율 비교")
    for i, cnt in enumerate(contours):
        area = cv2.contourArea(cnt)
        if area < 500:
            continue
        
        print(f"\n윤곽선 #{i}:")
        features.compare_bounding_methods(cnt)
    
    # 8. 기존 도형으로도 테스트
    if os.path.exists('test_shapes.jpg'):
        print("\n8. 기본 도형 특징 분석")
        features2 = ContourFeatures('test_shapes.jpg')
        contours2 = features2.get_contours()
        
        all_boundings2 = features2.draw_all_boundings(contours2, min_area=1000)
        cv2.imwrite('features_shapes_boundings.jpg', all_boundings2)
    
    print("\n윤곽선 특징 분석 테스트 완료! ✅")