# feature_detector.py
import cv2
import numpy as np

class FeatureDetector:
    """특징점 검출"""
    
    def __init__(self, image_path):
        self.image = cv2.imread(image_path)
        self.gray = cv2.cvtColor(self.image, cv2.COLOR_BGR2GRAY)
        print(f"이미지 로드: {image_path}")
    
    def detect_sift(self, n_features=0):
        """SIFT 특징점"""
        sift = cv2.SIFT_create(nfeatures=n_features)
        keypoints, descriptors = sift.detectAndCompute(self.gray, None)
        
        result = cv2.drawKeypoints(self.image, keypoints, None,
                                   flags=cv2.DRAW_MATCHES_FLAGS_DRAW_RICH_KEYPOINTS)
        
        print(f"SIFT: {len(keypoints)}개 키포인트")
        return result, keypoints, descriptors
    
    def detect_orb(self, n_features=500):
        """ORB 특징점"""
        orb = cv2.ORB_create(nfeatures=n_features)
        keypoints, descriptors = orb.detectAndCompute(self.gray, None)
        
        result = cv2.drawKeypoints(self.image, keypoints, None, 
                                   color=(0, 255, 0))
        
        print(f"ORB: {len(keypoints)}개 키포인트")
        return result, keypoints, descriptors
    
    @staticmethod
    def create_feature_test():
        """특징점 테스트 이미지"""
        img = np.ones((400, 600, 3), dtype=np.uint8) * 200
        
        # 다양한 패턴
        cv2.rectangle(img, (50, 50), (150, 150), (0, 0, 0), 3)
        cv2.circle(img, (300, 100), 50, (0, 0, 0), 3)
        
        pts = np.array([[450, 50], [550, 50], [500, 150]], dtype=np.int32)
        cv2.polylines(img, [pts], True, (0, 0, 0), 3)
        
        cv2.line(img, (50, 250), (550, 250), (0, 0, 0), 3)
        
        for i in range(50, 600, 50):
            cv2.circle(img, (i, 350), 10, (0, 0, 0), -1)
        
        cv2.imwrite('feature_test.jpg', img)
        return img


if __name__ == "__main__":
    print("=== 특징점 검출 테스트 ===\n")
    
    FeatureDetector.create_feature_test()
    detector = FeatureDetector('feature_test.jpg')
    
    # SIFT
    sift_result, sift_kp, sift_desc = detector.detect_sift()
    cv2.imwrite('sift_features.jpg', sift_result)
    
    # ORB
    orb_result, orb_kp, orb_desc = detector.detect_orb()
    cv2.imwrite('orb_features.jpg', orb_result)
    
    print("\n특징점 검출 완료! ✅")