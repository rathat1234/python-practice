# feature_matching_advanced.py
import cv2
import numpy as np
import matplotlib.pyplot as plt


class FeatureMatchingAdvanced:
    """특징 매칭 심화"""
    
    def __init__(self):
        # 특징 검출기
        self.sift = cv2.SIFT_create()
        self.orb = cv2.ORB_create(nfeatures=2000)
        
        # 매처
        self.bf_sift = cv2.BFMatcher(cv2.NORM_L2, crossCheck=False)
        self.bf_orb = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=False)
    
    def detect_and_match_sift(self, img1, img2):
        """SIFT 특징 검출 및 매칭"""
        # 특징 검출
        kp1, des1 = self.sift.detectAndCompute(img1, None)
        kp2, des2 = self.sift.detectAndCompute(img2, None)
        
        print(f"SIFT 특징점: img1={len(kp1)}, img2={len(kp2)}")
        
        # KNN 매칭
        matches = self.bf_sift.knnMatch(des1, des2, k=2)
        
        # Lowe's ratio test
        good_matches = []
        for m, n in matches:
            if m.distance < 0.75 * n.distance:
                good_matches.append(m)
        
        print(f"좋은 매칭: {len(good_matches)}")
        
        return kp1, kp2, good_matches
    
    def detect_and_match_orb(self, img1, img2):
        """ORB 특징 검출 및 매칭"""
        # 특징 검출
        kp1, des1 = self.orb.detectAndCompute(img1, None)
        kp2, des2 = self.orb.detectAndCompute(img2, None)
        
        print(f"ORB 특징점: img1={len(kp1)}, img2={len(kp2)}")
        
        # KNN 매칭
        matches = self.bf_orb.knnMatch(des1, des2, k=2)
        
        # Lowe's ratio test
        good_matches = []
        for m, n in matches:
            if m.distance < 0.75 * n.distance:
                good_matches.append(m)
        
        print(f"좋은 매칭: {len(good_matches)}")
        
        return kp1, kp2, good_matches
    
    def compute_homography(self, kp1, kp2, matches):
        """호모그래피 계산"""
        if len(matches) < 4:
            print("매칭이 부족합니다 (최소 4개 필요)")
            return None, None
        
        # 매칭된 점들 추출
        src_pts = np.float32([kp1[m.queryIdx].pt for m in matches]).reshape(-1, 1, 2)
        dst_pts = np.float32([kp2[m.trainIdx].pt for m in matches]).reshape(-1, 1, 2)
        
        # 호모그래피 계산 (RANSAC)
        M, mask = cv2.findHomography(src_pts, dst_pts, cv2.RANSAC, 5.0)
        
        # 인라이어 개수
        inliers = mask.ravel().sum()
        print(f"호모그래피: 인라이어={inliers}/{len(matches)}")
        
        return M, mask
    
    def visualize_matches(self, img1, kp1, img2, kp2, matches, mask=None):
        """매칭 시각화"""
        # 인라이어만 표시
        if mask is not None:
            matches_filtered = [m for m, msk in zip(matches, mask.ravel()) if msk]
        else:
            matches_filtered = matches
        
        # 그리기
        img_matches = cv2.drawMatches(img1, kp1, img2, kp2, 
                                      matches_filtered, None,
                                      flags=cv2.DrawMatchesFlags_NOT_DRAW_SINGLE_POINTS)
        
        return img_matches
    
    def compare_algorithms(self, img1, img2):
        """알고리즘 비교"""
        import time
        
        print("=== SIFT vs ORB 비교 ===\n")
        
        # SIFT
        print("SIFT:")
        start = time.time()
        kp1_sift, kp2_sift, matches_sift = self.detect_and_match_sift(img1, img2)
        M_sift, mask_sift = self.compute_homography(kp1_sift, kp2_sift, matches_sift)
        sift_time = time.time() - start
        print(f"시간: {sift_time:.3f}초\n")
        
        # ORB
        print("ORB:")
        start = time.time()
        kp1_orb, kp2_orb, matches_orb = self.detect_and_match_orb(img1, img2)
        M_orb, mask_orb = self.compute_homography(kp1_orb, kp2_orb, matches_orb)
        orb_time = time.time() - start
        print(f"시간: {orb_time:.3f}초\n")
        
        # 시각화
        vis_sift = self.visualize_matches(img1, kp1_sift, img2, kp2_sift, 
                                          matches_sift, mask_sift)
        vis_orb = self.visualize_matches(img1, kp1_orb, img2, kp2_orb, 
                                         matches_orb, mask_orb)
        
        cv2.imwrite('matches_sift.jpg', vis_sift)
        cv2.imwrite('matches_orb.jpg', vis_orb)
        
        print("비교 완료!")
        print(f"SIFT: {len(matches_sift)}개 매칭, {sift_time:.3f}초")
        print(f"ORB: {len(matches_orb)}개 매칭, {orb_time:.3f}초")


def create_test_images():
    """테스트 이미지 생성"""
    # 기본 이미지
    img = np.ones((400, 600, 3), dtype=np.uint8) * 255
    
    # 패턴 그리기
    for i in range(5):
        for j in range(8):
            x, y = 50 + j*70, 50 + i*70
            cv2.circle(img, (x, y), 20, (200-i*30, 100+j*15, 50+i*20), -1)
            cv2.rectangle(img, (x-10, y-10), (x+10, y+10), (0, 0, 0), 2)
    
    # 이미지 1 (원본)
    cv2.imwrite('test_img1.jpg', img)
    
    # 이미지 2 (이동 + 약간 회전)
    h, w = img.shape[:2]
    M = cv2.getRotationMatrix2D((w/2, h/2), 5, 1.0)
    M[0, 2] += 50  # x 이동
    img2 = cv2.warpAffine(img, M, (w, h), borderValue=(255, 255, 255))
    cv2.imwrite('test_img2.jpg', img2)
    
    print("테스트 이미지 생성 완료")


if __name__ == "__main__":
    print("=== 특징 매칭 심화 ===\n")
    
    # 테스트 이미지 생성
    create_test_images()
    
    # 이미지 로드
    img1 = cv2.imread('test_img1.jpg')
    img2 = cv2.imread('test_img2.jpg')
    
    # 매칭
    matcher = FeatureMatchingAdvanced()
    matcher.compare_algorithms(img1, img2)