# contour_detector.py
import cv2
import numpy as np
import os

class ContourDetector:
    """윤곽선 검출 클래스"""
    
    def __init__(self, image_path):
        self.image = cv2.imread(image_path)
        if self.image is None:
            raise ValueError(f"이미지를 불러올 수 없습니다: {image_path}")
        
        self.gray = cv2.cvtColor(self.image, cv2.COLOR_BGR2GRAY)
        print(f"이미지 로드: {image_path}")
    
    def find_contours(self, threshold_value=127, mode=cv2.RETR_EXTERNAL, 
                     method=cv2.CHAIN_APPROX_SIMPLE):
        """윤곽선 검출"""
        # 이진화
        _, binary = cv2.threshold(self.gray, threshold_value, 255, cv2.THRESH_BINARY)
        
        # 윤곽선 검출
        contours, hierarchy = cv2.findContours(binary, mode, method)
        
        print(f"검출된 윤곽선: {len(contours)}개")
        return contours, hierarchy, binary
    
    def find_contours_canny(self, t1=50, t2=150, mode=cv2.RETR_EXTERNAL,
                           method=cv2.CHAIN_APPROX_SIMPLE):
        """Canny 엣지 기반 윤곽선 검출"""
        # Canny 엣지
        edges = cv2.Canny(self.gray, t1, t2)
        
        # 윤곽선 검출
        contours, hierarchy = cv2.findContours(edges, mode, method)
        
        print(f"Canny 기반 검출: {len(contours)}개")
        return contours, hierarchy, edges
    
    def draw_contours(self, contours, mode='all'):
        """윤곽선 그리기"""
        result = self.image.copy()
        
        if mode == 'all':
            # 모든 윤곽선
            cv2.drawContours(result, contours, -1, (0, 255, 0), 2)
        
        elif mode == 'individual':
            # 각 윤곽선을 다른 색으로
            for i, cnt in enumerate(contours):
                color = tuple(np.random.randint(0, 255, 3).tolist())
                cv2.drawContours(result, [cnt], -1, color, 2)
        
        elif mode == 'filled':
            # 채워서 그리기
            cv2.drawContours(result, contours, -1, (0, 255, 0), -1)
        
        return result
    
    def get_contour_properties(self, contour):
        """윤곽선 속성 계산"""
        # 면적
        area = cv2.contourArea(contour)
        
        # 둘레
        perimeter = cv2.arcLength(contour, closed=True)
        
        # 중심점 (모멘트 사용)
        M = cv2.moments(contour)
        if M['m00'] != 0:
            cx = int(M['m10'] / M['m00'])
            cy = int(M['m01'] / M['m00'])
        else:
            cx, cy = 0, 0
        
        return {
            'area': area,
            'perimeter': perimeter,
            'center': (cx, cy)
        }
    
    def filter_contours(self, contours, min_area=100, max_area=None):
        """윤곽선 필터링"""
        filtered = []
        
        for cnt in contours:
            area = cv2.contourArea(cnt)
            
            if area < min_area:
                continue
            
            if max_area and area > max_area:
                continue
            
            filtered.append(cnt)
        
        print(f"필터링: {len(contours)}개 → {len(filtered)}개")
        return filtered
    
    def approx_contour(self, contour, epsilon_ratio=0.02):
        """윤곽선 근사"""
        perimeter = cv2.arcLength(contour, closed=True)
        epsilon = epsilon_ratio * perimeter
        approx = cv2.approxPolyDP(contour, epsilon, closed=True)
        
        return approx
    
    def analyze_contours(self, contours, min_area=100):
        """윤곽선 분석"""
        result = self.image.copy()
        
        for i, cnt in enumerate(contours):
            # 면적 필터
            area = cv2.contourArea(cnt)
            if area < min_area:
                continue
            
            # 속성 계산
            props = self.get_contour_properties(cnt)
            
            # 윤곽선 그리기
            cv2.drawContours(result, [cnt], -1, (0, 255, 0), 2)
            
            # 중심점 표시
            cx, cy = props['center']
            cv2.circle(result, (cx, cy), 5, (0, 0, 255), -1)
            
            # 정보 표시
            text = f"#{i}: A={int(area)}"
            cv2.putText(result, text, (cx-50, cy-10),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
        
        return result
    
    def compare_methods(self, contours_simple, contours_none):
        """근사 방법 비교"""
        print("\n=== 근사 방법 비교 ===")
        print(f"CHAIN_APPROX_SIMPLE:")
        for i, cnt in enumerate(contours_simple[:3]):
            print(f"  윤곽선 {i}: {len(cnt)} 점")
        
        print(f"\nCHAIN_APPROX_NONE:")
        for i, cnt in enumerate(contours_none[:3]):
            print(f"  윤곽선 {i}: {len(cnt)} 점")
    
    @staticmethod
    def create_test_shapes():
        """테스트용 도형 이미지 생성"""
        canvas = np.zeros((500, 700, 3), dtype=np.uint8)
        
        # 사각형
        cv2.rectangle(canvas, (50, 50), (200, 200), (255, 255, 255), -1)
        
        # 원
        cv2.circle(canvas, (400, 125), 80, (255, 255, 255), -1)
        
        # 삼각형
        triangle = np.array([[300, 350], [450, 350], [375, 250]], dtype=np.int32)
        cv2.fillPoly(canvas, [triangle], (255, 255, 255))
        
        # 타원
        cv2.ellipse(canvas, (150, 400), (80, 50), 0, 0, 360, (255, 255, 255), -1)
        
        # 다각형
        pentagon = np.array([
            [550, 300], [650, 350], [620, 450],
            [580, 480], [510, 430]
        ], dtype=np.int32)
        cv2.fillPoly(canvas, [pentagon], (255, 255, 255))
        
        # 작은 노이즈
        for _ in range(20):
            x = np.random.randint(0, 700)
            y = np.random.randint(0, 500)
            cv2.circle(canvas, (x, y), 3, (255, 255, 255), -1)
        
        cv2.imwrite('test_shapes.jpg', canvas)
        print("테스트 도형 생성: test_shapes.jpg")
        
        return canvas


# 테스트 코드
if __name__ == "__main__":
    print("=== 윤곽선 검출 테스트 ===\n")
    
    # 1. 테스트 이미지 생성
    print("1. 테스트 도형 생성")
    ContourDetector.create_test_shapes()
    
    # 2. 윤곽선 검출 기본
    print("\n2. 기본 윤곽선 검출")
    detector = ContourDetector('test_shapes.jpg')
    
    contours, hierarchy, binary = detector.find_contours(threshold_value=127)
    cv2.imwrite('contour_binary.jpg', binary)
    
    # 3. 윤곽선 그리기
    print("\n3. 윤곽선 그리기")
    
    # 모든 윤곽선
    drawn_all = detector.draw_contours(contours, mode='all')
    cv2.imwrite('contour_drawn_all.jpg', drawn_all)
    
    # 개별 색상
    drawn_individual = detector.draw_contours(contours, mode='individual')
    cv2.imwrite('contour_drawn_individual.jpg', drawn_individual)
    
    # 채우기
    drawn_filled = detector.draw_contours(contours, mode='filled')
    cv2.imwrite('contour_drawn_filled.jpg', drawn_filled)
    
    # 4. 윤곽선 필터링
    print("\n4. 윤곽선 필터링 (면적 기준)")
    filtered = detector.filter_contours(contours, min_area=500)
    
    drawn_filtered = detector.draw_contours(filtered, mode='individual')
    cv2.imwrite('contour_filtered.jpg', drawn_filtered)
    
    # 5. 윤곽선 분석
    print("\n5. 윤곽선 분석")
    analyzed = detector.analyze_contours(contours, min_area=500)
    cv2.imwrite('contour_analyzed.jpg', analyzed)
    
    # 6. 윤곽선 근사
    print("\n6. 윤곽선 근사")
    result_approx = detector.image.copy()
    
    for cnt in filtered:
        # 원본
        cv2.drawContours(result_approx, [cnt], -1, (0, 255, 0), 2)
        
        # 근사
        approx = detector.approx_contour(cnt, epsilon_ratio=0.02)
        cv2.drawContours(result_approx, [approx], -1, (0, 0, 255), 2)
        
        print(f"점 개수: {len(cnt)} → {len(approx)}")
    
    cv2.imwrite('contour_approx.jpg', result_approx)
    
    # 7. Canny 기반 검출
    print("\n7. Canny 기반 윤곽선 검출")
    contours_canny, _, edges = detector.find_contours_canny(t1=50, t2=150)
    cv2.imwrite('contour_canny_edges.jpg', edges)
    
    drawn_canny = detector.draw_contours(contours_canny, mode='all')
    cv2.imwrite('contour_canny_drawn.jpg', drawn_canny)
    
    # 8. 근사 방법 비교
    print("\n8. 근사 방법 비교")
    contours_simple, _, _ = detector.find_contours(method=cv2.CHAIN_APPROX_SIMPLE)
    contours_none, _, _ = detector.find_contours(method=cv2.CHAIN_APPROX_NONE)
    
    detector.compare_methods(contours_simple, contours_none)
    
    # 9. 계층 구조 비교
    print("\n9. 검색 모드 비교")
    
    # RETR_EXTERNAL
    cnt_external, _, _ = detector.find_contours(mode=cv2.RETR_EXTERNAL)
    print(f"RETR_EXTERNAL: {len(cnt_external)}개")
    
    # RETR_LIST
    cnt_list, _, _ = detector.find_contours(mode=cv2.RETR_LIST)
    print(f"RETR_LIST: {len(cnt_list)}개")
    
    # RETR_TREE
    cnt_tree, hier_tree, _ = detector.find_contours(mode=cv2.RETR_TREE)
    print(f"RETR_TREE: {len(cnt_tree)}개")
    
    print("\n윤곽선 검출 테스트 완료! ✅")