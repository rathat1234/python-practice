# template_matcher.py
import cv2
import numpy as np
import os

class TemplateMatcher:
    """템플릿 매칭 클래스"""
    
    def __init__(self, image_path):
        self.image = cv2.imread(image_path)
        if self.image is None:
            raise ValueError(f"이미지를 불러올 수 없습니다: {image_path}")
        
        self.gray = cv2.cvtColor(self.image, cv2.COLOR_BGR2GRAY)
        print(f"이미지 로드: {image_path}")
    
    def match_template(self, template_path, method=cv2.TM_CCOEFF_NORMED):
        """템플릿 매칭"""
        template = cv2.imread(template_path)
        if template is None:
            raise ValueError(f"템플릿을 불러올 수 없습니다: {template_path}")
        
        template_gray = cv2.cvtColor(template, cv2.COLOR_BGR2GRAY)
        h, w = template_gray.shape
        
        # 매칭
        result = cv2.matchTemplate(self.gray, template_gray, method)
        
        # 최소/최대값 및 위치
        min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(result)
        
        # 방법에 따라 위치 선택
        if method in [cv2.TM_SQDIFF, cv2.TM_SQDIFF_NORMED]:
            top_left = min_loc
            match_val = min_val
        else:
            top_left = max_loc
            match_val = max_val
        
        bottom_right = (top_left[0] + w, top_left[1] + h)
        
        print(f"매칭 완료: 신뢰도={match_val:.4f}")
        print(f"위치: {top_left} ~ {bottom_right}")
        
        return top_left, bottom_right, match_val, result
    
    def draw_match(self, top_left, bottom_right, color=(0, 255, 0), thickness=3):
        """매칭 결과 그리기"""
        result = self.image.copy()
        cv2.rectangle(result, top_left, bottom_right, color, thickness)
        return result
    
    def compare_methods(self, template_path):
        """모든 매칭 방법 비교"""
        methods = {
            'TM_SQDIFF': cv2.TM_SQDIFF,
            'TM_SQDIFF_NORMED': cv2.TM_SQDIFF_NORMED,
            'TM_CCORR': cv2.TM_CCORR,
            'TM_CCORR_NORMED': cv2.TM_CCORR_NORMED,
            'TM_CCOEFF': cv2.TM_CCOEFF,
            'TM_CCOEFF_NORMED': cv2.TM_CCOEFF_NORMED
        }
        
        results = {}
        
        print("\n=== 매칭 방법 비교 ===")
        for name, method in methods.items():
            tl, br, val, _ = self.match_template(template_path, method)
            results[name] = (tl, br, val)
            print(f"{name:20s}: 신뢰도={val:.4f}, 위치={tl}")
        
        return results
    
    def visualize_result_map(self, result, method):
        """결과 맵 시각화"""
        # 정규화
        result_normalized = cv2.normalize(result, None, 0, 255, cv2.NORM_MINMAX, cv2.CV_8U)
        
        # 컬러맵 적용
        result_colored = cv2.applyColorMap(result_normalized, cv2.COLORMAP_JET)
        
        return result_colored
    
    @staticmethod
    def create_test_scene():
        """테스트용 장면 이미지 생성"""
        # 배경
        scene = np.random.randint(100, 150, (600, 800, 3), dtype=np.uint8)
        
        # 로고 1 (빨강 원)
        cv2.circle(scene, (150, 150), 60, (0, 0, 255), -1)
        cv2.circle(scene, (150, 150), 40, (255, 255, 255), -1)
        cv2.putText(scene, "A", (135, 165),
                   cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 0, 255), 3)
        
        # 로고 2 (파랑 사각형)
        cv2.rectangle(scene, (350, 100), (500, 200), (255, 0, 0), -1)
        cv2.rectangle(scene, (370, 120), (480, 180), (255, 255, 255), -1)
        cv2.putText(scene, "B", (400, 165),
                   cv2.FONT_HERSHEY_SIMPLEX, 1.5, (255, 0, 0), 3)
        
        # 로고 3 (초록 삼각형)
        triangle = np.array([[650, 200], [750, 200], [700, 100]], dtype=np.int32)
        cv2.fillPoly(scene, [triangle], (0, 255, 0))
        cv2.putText(scene, "C", (680, 170),
                   cv2.FONT_HERSHEY_SIMPLEX, 1.5, (255, 255, 255), 3)
        
        # 추가 객체들
        cv2.circle(scene, (150, 400), 50, (0, 255, 255), -1)
        cv2.rectangle(scene, (350, 350), (480, 450), (255, 0, 255), -1)
        cv2.circle(scene, (650, 450), 55, (0, 165, 255), -1)
        
        cv2.imwrite('test_scene.jpg', scene)
        print("테스트 장면 생성: test_scene.jpg")
        
        return scene
    
    @staticmethod
    def create_template(template_type='A'):
        """템플릿 생성"""
        if template_type == 'A':
            # 빨강 원 로고
            template = np.ones((120, 120, 3), dtype=np.uint8) * 128
            cv2.circle(template, (60, 60), 60, (0, 0, 255), -1)
            cv2.circle(template, (60, 60), 40, (255, 255, 255), -1)
            cv2.putText(template, "A", (45, 75),
                       cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 0, 255), 3)
            cv2.imwrite('template_A.jpg', template)
            print("템플릿 A 생성: template_A.jpg")
        
        elif template_type == 'B':
            # 파랑 사각형 로고
            template = np.ones((120, 160, 3), dtype=np.uint8) * 128
            cv2.rectangle(template, (10, 10), (150, 110), (255, 0, 0), -1)
            cv2.rectangle(template, (30, 30), (130, 90), (255, 255, 255), -1)
            cv2.putText(template, "B", (60, 75),
                       cv2.FONT_HERSHEY_SIMPLEX, 1.5, (255, 0, 0), 3)
            cv2.imwrite('template_B.jpg', template)
            print("템플릿 B 생성: template_B.jpg")
        
        elif template_type == 'C':
            # 초록 삼각형 로고
            template = np.ones((120, 120, 3), dtype=np.uint8) * 128
            triangle = np.array([[10, 110], [110, 110], [60, 10]], dtype=np.int32)
            cv2.fillPoly(template, [triangle], (0, 255, 0))
            cv2.putText(template, "C", (40, 80),
                       cv2.FONT_HERSHEY_SIMPLEX, 1.5, (255, 255, 255), 3)
            cv2.imwrite('template_C.jpg', template)
            print("템플릿 C 생성: template_C.jpg")
        
        return template


# 테스트 코드
if __name__ == "__main__":
    print("=== 템플릿 매칭 테스트 ===\n")
    
    # 1. 테스트 이미지 생성
    print("1. 테스트 장면 및 템플릿 생성")
    TemplateMatcher.create_test_scene()
    TemplateMatcher.create_template('A')
    TemplateMatcher.create_template('B')
    TemplateMatcher.create_template('C')
    
    # 2. 기본 매칭
    print("\n2. 기본 템플릿 매칭 (TM_CCOEFF_NORMED)")
    matcher = TemplateMatcher('test_scene.jpg')
    
    # 템플릿 A 매칭
    tl, br, val, result_map = matcher.match_template('template_A.jpg')
    matched = matcher.draw_match(tl, br, color=(0, 255, 0))
    cv2.imwrite('match_result_A.jpg', matched)
    
    # 결과 맵 시각화
    result_colored = matcher.visualize_result_map(result_map, cv2.TM_CCOEFF_NORMED)
    cv2.imwrite('match_heatmap_A.jpg', result_colored)
    
    # 3. 모든 매칭 방법 비교
    print("\n3. 매칭 방법 비교")
    results = matcher.compare_methods('template_A.jpg')
    
    # 각 방법별 결과 저장
    for i, (name, (tl, br, val)) in enumerate(results.items()):
        matched_temp = matcher.draw_match(tl, br, color=(0, 255, 0))
        cv2.putText(matched_temp, f"{name}: {val:.4f}", (10, 30),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        cv2.imwrite(f'match_{name}.jpg', matched_temp)
    
    # 4. 다른 템플릿들 매칭
    print("\n4. 다른 템플릿 매칭")
    
    # 템플릿 B
    tl_b, br_b, val_b, _ = matcher.match_template('template_B.jpg')
    matched_b = matcher.draw_match(tl_b, br_b, color=(255, 0, 0))
    cv2.imwrite('match_result_B.jpg', matched_b)
    
    # 템플릿 C
    tl_c, br_c, val_c, _ = matcher.match_template('template_C.jpg')
    matched_c = matcher.draw_match(tl_c, br_c, color=(0, 255, 255))
    cv2.imwrite('match_result_C.jpg', matched_c)
    
    # 5. 모든 템플릿 동시 표시
    print("\n5. 모든 매칭 결과 통합")
    result_all = matcher.image.copy()
    cv2.rectangle(result_all, tl, br, (0, 255, 0), 3)
    cv2.putText(result_all, f"A:{val:.2f}", (tl[0], tl[1]-10),
               cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
    
    cv2.rectangle(result_all, tl_b, br_b, (255, 0, 0), 3)
    cv2.putText(result_all, f"B:{val_b:.2f}", (tl_b[0], tl_b[1]-10),
               cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 0, 0), 2)
    
    cv2.rectangle(result_all, tl_c, br_c, (0, 255, 255), 3)
    cv2.putText(result_all, f"C:{val_c:.2f}", (tl_c[0], tl_c[1]-10),
               cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)
    
    cv2.imwrite('match_result_all.jpg', result_all)
    
    print("\n템플릿 매칭 기초 테스트 완료! ✅")