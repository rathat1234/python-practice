# week2_cheatsheet.py
"""
Week 2 OpenCV 핵심 함수 치트시트
"""

import cv2
import numpy as np

class Week2Cheatsheet:
    """Week 2 핵심 함수 모음"""
    
    @staticmethod
    def image_basics():
        """이미지 기초"""
        # 읽기/쓰기
        img = cv2.imread('image.jpg')
        cv2.imwrite('output.jpg', img)
        
        # 속성
        h, w, c = img.shape
        dtype = img.dtype
        size = img.size
        
        # 색상 변환
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
        
        return img, gray, hsv
    
    @staticmethod
    def image_processing():
        """이미지 처리"""
        img = cv2.imread('image.jpg')
        
        # 크기 조정
        resized = cv2.resize(img, (640, 480))
        resized2 = cv2.resize(img, None, fx=0.5, fy=0.5)
        
        # 회전
        h, w = img.shape[:2]
        M = cv2.getRotationMatrix2D((w//2, h//2), 45, 1.0)
        rotated = cv2.warpAffine(img, M, (w, h))
        
        # 반전
        flipped_h = cv2.flip(img, 1)  # 좌우
        flipped_v = cv2.flip(img, 0)  # 상하
        
        # 자르기
        cropped = img[100:300, 50:250]
        
        return resized, rotated, cropped
    
    @staticmethod
    def filtering():
        """필터링"""
        img = cv2.imread('image.jpg')
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        
        # 블러
        gaussian = cv2.GaussianBlur(img, (5, 5), 0)
        median = cv2.medianBlur(img, 5)
        bilateral = cv2.bilateralFilter(img, 9, 75, 75)
        
        # 엣지
        edges = cv2.Canny(gray, 50, 150)
        
        # 히스토그램
        equalized = cv2.equalizeHist(gray)
        clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
        enhanced = clahe.apply(gray)
        
        # 모폴로지
        kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (5, 5))
        eroded = cv2.erode(gray, kernel, iterations=1)
        dilated = cv2.dilate(gray, kernel, iterations=1)
        
        return gaussian, edges, enhanced
    
    @staticmethod
    def color_detection():
        """색상 검출"""
        img = cv2.imread('image.jpg')
        hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
        
        # 빨강 검출
        lower_red1 = np.array([0, 100, 100])
        upper_red1 = np.array([10, 255, 255])
        mask1 = cv2.inRange(hsv, lower_red1, upper_red1)
        
        lower_red2 = np.array([170, 100, 100])
        upper_red2 = np.array([180, 255, 255])
        mask2 = cv2.inRange(hsv, lower_red2, upper_red2)
        
        mask = mask1 | mask2
        result = cv2.bitwise_and(img, img, mask=mask)
        
        return result, mask
    
    @staticmethod
    def transforms():
        """변환"""
        img = cv2.imread('image.jpg')
        
        # Affine (3점)
        src_pts = np.float32([[0, 0], [100, 0], [0, 100]])
        dst_pts = np.float32([[10, 10], [110, 20], [20, 110]])
        M_affine = cv2.getAffineTransform(src_pts, dst_pts)
        affine = cv2.warpAffine(img, M_affine, (img.shape[1], img.shape[0]))
        
        # Perspective (4점)
        src_pts = np.float32([[0, 0], [100, 0], [100, 100], [0, 100]])
        dst_pts = np.float32([[10, 10], [110, 20], [100, 110], [20, 100]])
        M_persp = cv2.getPerspectiveTransform(src_pts, dst_pts)
        perspective = cv2.warpPerspective(img, M_persp, (img.shape[1], img.shape[0]))
        
        return affine, perspective
    
    @staticmethod
    def contours():
        """윤곽선"""
        img = cv2.imread('image.jpg')
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        _, binary = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)
        
        # 검출
        contours, hierarchy = cv2.findContours(binary, cv2.RETR_EXTERNAL, 
                                               cv2.CHAIN_APPROX_SIMPLE)
        
        # 그리기
        result = img.copy()
        cv2.drawContours(result, contours, -1, (0, 255, 0), 2)
        
        # 속성
        if len(contours) > 0:
            cnt = contours[0]
            area = cv2.contourArea(cnt)
            perimeter = cv2.arcLength(cnt, True)
            
            # 근사
            epsilon = 0.02 * perimeter
            approx = cv2.approxPolyDP(cnt, epsilon, True)
            
            # 바운딩
            x, y, w, h = cv2.boundingRect(cnt)
            rect = cv2.minAreaRect(cnt)
            
        return result, contours
    
    @staticmethod
    def template_matching():
        """템플릿 매칭"""
        img = cv2.imread('scene.jpg', cv2.IMREAD_GRAYSCALE)
        template = cv2.imread('template.jpg', cv2.IMREAD_GRAYSCALE)
        
        # 매칭
        result = cv2.matchTemplate(img, template, cv2.TM_CCOEFF_NORMED)
        min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(result)
        
        # 위치
        top_left = max_loc
        h, w = template.shape
        bottom_right = (top_left[0] + w, top_left[1] + h)
        
        return top_left, bottom_right
    
    @staticmethod
    def feature_detection():
        """특징점 검출"""
        img = cv2.imread('image.jpg')
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        
        # SIFT
        sift = cv2.SIFT_create()
        kp_sift, desc_sift = sift.detectAndCompute(gray, None)
        
        # ORB
        orb = cv2.ORB_create(500)
        kp_orb, desc_orb = orb.detectAndCompute(gray, None)
        
        return kp_sift, desc_sift, kp_orb, desc_orb
    
    @staticmethod
    def feature_matching():
        """특징 매칭"""
        # SIFT용
        bf = cv2.BFMatcher(cv2.NORM_L2)
        matches = bf.knnMatch(desc1, desc2, k=2)
        
        # Lowe's ratio test
        good = []
        for m, n in matches:
            if m.distance < 0.75 * n.distance:
                good.append(m)
        
        # 호모그래피
        if len(good) >= 4:
            src_pts = np.float32([kp1[m.queryIdx].pt for m in good]).reshape(-1, 1, 2)
            dst_pts = np.float32([kp2[m.trainIdx].pt for m in good]).reshape(-1, 1, 2)
            M, mask = cv2.findHomography(src_pts, dst_pts, cv2.RANSAC, 5.0)
        
        return good, M


# 실습 문제
def practice_problems():
    """Week 2 복습 실습 문제"""
    
    print("=== Week 2 복습 실습 문제 ===\n")
    
    # 테스트 이미지 생성
    test_img = np.ones((400, 600, 3), dtype=np.uint8) * 200
    cv2.rectangle(test_img, (100, 100), (300, 300), (0, 0, 0), -1)
    cv2.circle(test_img, (450, 200), 80, (255, 0, 0), -1)
    cv2.imwrite('practice_test.jpg', test_img)
    
    print("문제 1: 이미지를 50% 크기로 줄이고 45도 회전하세요.")
    # 풀이
    img = cv2.imread('practice_test.jpg')
    resized = cv2.resize(img, None, fx=0.5, fy=0.5)
    h, w = resized.shape[:2]
    M = cv2.getRotationMatrix2D((w//2, h//2), 45, 1.0)
    rotated = cv2.warpAffine(resized, M, (w, h))
    cv2.imwrite('practice1_answer.jpg', rotated)
    print("✓ 완료: practice1_answer.jpg\n")
    
    print("문제 2: Canny 엣지를 검출하고 윤곽선을 그리세요.")
    # 풀이
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    edges = cv2.Canny(gray, 50, 150)
    contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    result = img.copy()
    cv2.drawContours(result, contours, -1, (0, 255, 0), 2)
    cv2.imwrite('practice2_answer.jpg', result)
    print("✓ 완료: practice2_answer.jpg\n")
    
    print("문제 3: 윤곽선의 면적과 둘레를 계산하세요.")
    # 풀이
    for i, cnt in enumerate(contours):
        area = cv2.contourArea(cnt)
        perimeter = cv2.arcLength(cnt, True)
        print(f"  윤곽선 {i}: 면적={area:.2f}, 둘레={perimeter:.2f}")
    print()
    
    print("문제 4: CLAHE를 적용하여 이미지를 향상하세요.")
    # 풀이
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
    enhanced = clahe.apply(gray)
    cv2.imwrite('practice4_answer.jpg', enhanced)
    print("✓ 완료: practice4_answer.jpg\n")
    
    print("문제 5: 파란 원만 검출하세요 (HSV).")
    # 풀이
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    lower_blue = np.array([100, 50, 50])
    upper_blue = np.array([130, 255, 255])
    mask = cv2.inRange(hsv, lower_blue, upper_blue)
    blue_only = cv2.bitwise_and(img, img, mask=mask)
    cv2.imwrite('practice5_answer.jpg', blue_only)
    print("✓ 완료: practice5_answer.jpg\n")
    
    print("모든 실습 문제 완료! ✅")


if __name__ == "__main__":
    print("=== Week 2 치트시트 & 복습 ===\n")
    
    # 실습 문제
    practice_problems()
    
    print("\n치트시트 코드 확인 완료!")