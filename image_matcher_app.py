# image_matcher_app.py
import cv2
import numpy as np
import sys

class ImageMatcherApp:
    """이미지 매칭 애플리케이션"""
    
    def __init__(self):
        self.img1 = None
        self.img2 = None
    
    def load_images(self, path1, path2):
        self.img1 = cv2.imread(path1)
        self.img2 = cv2.imread(path2)
        self.gray1 = cv2.cvtColor(self.img1, cv2.COLOR_BGR2GRAY)
        self.gray2 = cv2.cvtColor(self.img2, cv2.COLOR_BGR2GRAY)
        print(f"이미지 로드: {path1}, {path2}")
    
    def match_and_find(self, method='sift'):
        if method == 'sift':
            detector = cv2.SIFT_create()
            matcher = cv2.BFMatcher(cv2.NORM_L2)
        else:
            detector = cv2.ORB_create(1000)
            matcher = cv2.BFMatcher(cv2.NORM_HAMMING)
        
        kp1, desc1 = detector.detectAndCompute(self.gray1, None)
        kp2, desc2 = detector.detectAndCompute(self.gray2, None)
        
        matches = matcher.knnMatch(desc1, desc2, k=2)
        
        good = []
        for m, n in matches:
            if m.distance < 0.75 * n.distance:
                good.append(m)
        
        match_img = cv2.drawMatches(self.img1, kp1, self.img2, kp2, good, None,
                                    flags=cv2.DrawMatchesFlags_NOT_DRAW_SINGLE_POINTS)
        
        print(f"{method.upper()} 매칭: {len(good)}개")
        
        # 호모그래피
        if len(good) >= 4:
            src_pts = np.float32([kp1[m.queryIdx].pt for m in good]).reshape(-1, 1, 2)
            dst_pts = np.float32([kp2[m.trainIdx].pt for m in good]).reshape(-1, 1, 2)
            
            M, mask = cv2.findHomography(src_pts, dst_pts, cv2.RANSAC, 5.0)
            
            h, w = self.gray1.shape
            pts = np.float32([[0, 0], [0, h-1], [w-1, h-1], [w-1, 0]]).reshape(-1, 1, 2)
            dst = cv2.perspectiveTransform(pts, M)
            
            result = self.img2.copy()
            cv2.polylines(result, [np.int32(dst)], True, (0, 255, 0), 5)
            
            return match_img, result, M
        
        return match_img, self.img2, None


if __name__ == "__main__":
    print("=== 이미지 매칭 앱 ===\n")
    
    app = ImageMatcherApp()
    
    if len(sys.argv) >= 3:
        app.load_images(sys.argv[1], sys.argv[2])
    else:
        app.load_images('object.jpg', 'scene_match.jpg')
    
    match_img, result, M = app.match_and_find('sift')
    
    cv2.imwrite('image_matcher_matches.jpg', match_img)
    cv2.imwrite('image_matcher_result.jpg', result)
    
    if M is not None:
        print("\n호모그래피 추정 성공!")
    
    print("결과 저장 완료 ✅")