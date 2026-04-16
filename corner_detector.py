# corner_detector.py
import cv2
import numpy as np

class CornerDetector:
    """코너 검출"""
    
    def __init__(self, image_path):
        self.image = cv2.imread(image_path)
        self.gray = cv2.cvtColor(self.image, cv2.COLOR_BGR2GRAY)
        self.gray = np.float32(self.gray)
        print(f"이미지 로드: {image_path}")
    
    def harris_corner(self, block_size=2, ksize=3, k=0.04, threshold=0.01):
        """Harris Corner 검출"""
        dst = cv2.cornerHarris(self.gray, block_size, ksize, k)
        dst = cv2.dilate(dst, None)
        
        # 임계값
        threshold_val = threshold * dst.max()
        
        result = self.image.copy()
        result[dst > threshold_val] = [0, 0, 255]
        
        corners = np.argwhere(dst > threshold_val)
        print(f"Harris 코너: {len(corners)}개")
        
        return result, corners
    
    def shi_tomasi_corner(self, max_corners=100, quality=0.01, min_distance=10):
        """Shi-Tomasi Corner 검출"""
        corners = cv2.goodFeaturesToTrack(self.gray.astype(np.uint8), 
                                          max_corners, quality, min_distance)
        
        result = self.image.copy()
        if corners is not None:
            corners = np.int0(corners)
            for corner in corners:
                x, y = corner.ravel()
                cv2.circle(result, (x, y), 5, (0, 255, 0), -1)
            
            print(f"Shi-Tomasi 코너: {len(corners)}개")
        
        return result, corners
    
    def subpix_corners(self, corners, win_size=5):
        """서브픽셀 정확도"""
        criteria = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 100, 0.001)
        corners_refined = cv2.cornerSubPix(self.gray.astype(np.uint8), 
                                           corners, (win_size, win_size), 
                                           (-1, -1), criteria)
        
        print("서브픽셀 정제 완료")
        return corners_refined
    
    @staticmethod
    def create_corner_test():
        """코너 테스트 이미지"""
        img = np.ones((500, 500, 3), dtype=np.uint8) * 255
        
        # 체스보드
        for i in range(0, 500, 50):
            for j in range(0, 500, 50):
                if (i//50 + j//50) % 2 == 0:
                    cv2.rectangle(img, (i, j), (i+50, j+50), (0, 0, 0), -1)
        
        cv2.imwrite('corner_test.jpg', img)
        return img


if __name__ == "__main__":
    print("=== 코너 검출 테스트 ===\n")
    
    CornerDetector.create_corner_test()
    detector = CornerDetector('corner_test.jpg')
    
    # Harris
    harris_result, harris_corners = detector.harris_corner()
    cv2.imwrite('harris_corners.jpg', harris_result)
    
    # Shi-Tomasi
    shi_result, shi_corners = detector.shi_tomasi_corner(max_corners=50)
    cv2.imwrite('shi_tomasi_corners.jpg', shi_result)
    
    # 서브픽셀
    if shi_corners is not None:
        refined = detector.subpix_corners(shi_corners.astype(np.float32))
    
    print("\n코너 검출 완료! ✅")