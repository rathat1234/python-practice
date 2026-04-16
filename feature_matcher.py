# feature_matcher.py
import cv2
import numpy as np

class FeatureMatcher:
    """특징 매칭"""
    
    def __init__(self):
        pass
    
    def match_features(self, img1_path, img2_path, method='sift'):
        """특징 매칭"""
        img1 = cv2.imread(img1_path)
        img2 = cv2.imread(img2_path)
        gray1 = cv2.cvtColor(img1, cv2.COLOR_BGR2GRAY)
        gray2 = cv2.cvtColor(img2, cv2.COLOR_BGR2GRAY)
        
        if method == 'sift':
            detector = cv2.SIFT_create()
            bf = cv2.BFMatcher(cv2.NORM_L2, crossCheck=False)
        else:  # orb
            detector = cv2.ORB_create()
            bf = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=False)
        
        kp1, desc1 = detector.detectAndCompute(gray1, None)
        kp2, desc2 = detector.detectAndCompute(gray2, None)
        
        matches = bf.knnMatch(desc1, desc2, k=2)
        
        # Lowe's ratio test
        good = []
        for m, n in matches:
            if m.distance < 0.75 * n.distance:
                good.append(m)
        
        result = cv2.drawMatches(img1, kp1, img2, kp2, good, None,
                                flags=cv2.DrawMatchesFlags_NOT_DRAW_SINGLE_POINTS)
        
        print(f"{method.upper()}: {len(kp1)}개 ↔ {len(kp2)}개")
        print(f"매칭: {len(good)}개")
        
        return result, kp1, kp2, good
    
    def find_homography(self, img1_path, img2_path):
        """호모그래피 추정"""
        img1 = cv2.imread(img1_path)
        img2 = cv2.imread(img2_path)
        gray1 = cv2.cvtColor(img1, cv2.COLOR_BGR2GRAY)
        gray2 = cv2.cvtColor(img2, cv2.COLOR_BGR2GRAY)
        
        sift = cv2.SIFT_create()
        kp1, desc1 = sift.detectAndCompute(gray1, None)
        kp2, desc2 = sift.detectAndCompute(gray2, None)
        
        bf = cv2.BFMatcher()
        matches = bf.knnMatch(desc1, desc2, k=2)
        
        good = []
        for m, n in matches:
            if m.distance < 0.75 * n.distance:
                good.append(m)
        
        if len(good) >= 4:
            src_pts = np.float32([kp1[m.queryIdx].pt for m in good]).reshape(-1, 1, 2)
            dst_pts = np.float32([kp2[m.trainIdx].pt for m in good]).reshape(-1, 1, 2)
            
            M, mask = cv2.findHomography(src_pts, dst_pts, cv2.RANSAC, 5.0)
            
            h, w = gray1.shape
            pts = np.float32([[0, 0], [0, h-1], [w-1, h-1], [w-1, 0]]).reshape(-1, 1, 2)
            dst = cv2.perspectiveTransform(pts, M)
            
            img2_marked = img2.copy()
            cv2.polylines(img2_marked, [np.int32(dst)], True, (0, 255, 0), 3)
            
            print(f"호모그래피 추정 성공: {len(good)}개 매칭")
            return img2_marked, M
        
        print("호모그래피 추정 실패")
        return img2, None


if __name__ == "__main__":
    print("=== 특징 매칭 테스트 ===\n")
    
    # 테스트용 이미지 생성
    img1 = np.ones((300, 400, 3), dtype=np.uint8) * 255
    cv2.rectangle(img1, (50, 50), (350, 250), (0, 0, 0), 3)
    cv2.circle(img1, (200, 150), 60, (0, 0, 0), 3)
    cv2.putText(img1, "OBJECT", (130, 160),
               cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 0), 2)
    cv2.imwrite('object.jpg', img1)
    
    img2 = np.ones((400, 600, 3), dtype=np.uint8) * 220
    cv2.rectangle(img2, (150, 100), (450, 300), (0, 0, 0), 3)
    cv2.circle(img2, (300, 200), 60, (0, 0, 0), 3)
    cv2.putText(img2, "OBJECT", (230, 210),
               cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 0), 2)
    cv2.imwrite('scene_match.jpg', img2)
    
    matcher = FeatureMatcher()
    
    # SIFT 매칭
    result_sift, kp1, kp2, good = matcher.match_features('object.jpg', 'scene_match.jpg', 'sift')
    cv2.imwrite('feature_match_sift.jpg', result_sift)
    
    # ORB 매칭
    result_orb, _, _, _ = matcher.match_features('object.jpg', 'scene_match.jpg', 'orb')
    cv2.imwrite('feature_match_orb.jpg', result_orb)
    
    # 호모그래피
    homography_result, M = matcher.find_homography('object.jpg', 'scene_match.jpg')
    cv2.imwrite('homography_result.jpg', homography_result)
    
    print("\n특징 매칭 완료! ✅")