# panorama_generator.py
import cv2
import numpy as np
import os


class PanoramaGenerator:
    """파노라마 생성기"""
    
    def __init__(self):
        self.sift = cv2.SIFT_create()
        self.bf = cv2.BFMatcher(cv2.NORM_L2, crossCheck=False)
    
    def create_panorama(self, images):
        """다중 이미지 파노라마"""
        if len(images) < 2:
            print("최소 2개 이미지 필요")
            return None
        
        # 첫 번째 이미지부터 시작
        result = images[0]
        
        # 순차적으로 스티칭
        for i in range(1, len(images)):
            print(f"\n스티칭: 이미지 {i}/{len(images)-1}")
            result = self.stitch_pair(result, images[i])
            
            if result is None:
                print(f"이미지 {i} 스티칭 실패")
                return None
        
        return result
    
    def stitch_pair(self, img1, img2):
        """2개 이미지 스티칭 (개선 버전)"""
        # 1. 특징 검출
        gray1 = cv2.cvtColor(img1, cv2.COLOR_BGR2GRAY)
        gray2 = cv2.cvtColor(img2, cv2.COLOR_BGR2GRAY)
        
        kp1, des1 = self.sift.detectAndCompute(gray1, None)
        kp2, des2 = self.sift.detectAndCompute(gray2, None)
        
        if des1 is None or des2 is None:
            print("특징 검출 실패")
            return None
        
        # 2. 매칭
        matches = self.bf.knnMatch(des1, des2, k=2)
        
        # Lowe's ratio test
        good = []
        for pair in matches:
            if len(pair) == 2:
                m, n = pair
                if m.distance < 0.75 * n.distance:
                    good.append(m)
        
        print(f"  특징점: {len(kp1)}, {len(kp2)}")
        print(f"  좋은 매칭: {len(good)}")
        
        if len(good) < 10:
            print("  매칭 부족")
            return None
        
        # 3. 호모그래피
        src_pts = np.float32([kp1[m.queryIdx].pt for m in good]).reshape(-1, 1, 2)
        dst_pts = np.float32([kp2[m.trainIdx].pt for m in good]).reshape(-1, 1, 2)
        
        M, mask = cv2.findHomography(src_pts, dst_pts, cv2.RANSAC, 5.0)
        
        if M is None:
            print("  호모그래피 계산 실패")
            return None
        
        # 인라이어 비율
        inlier_ratio = mask.ravel().sum() / len(mask)
        print(f"  인라이어 비율: {inlier_ratio*100:.1f}%")
        
        # 4. 캔버스 크기 계산
        h1, w1 = img1.shape[:2]
        h2, w2 = img2.shape[:2]
        
        pts1 = np.float32([[0, 0], [0, h1], [w1, h1], [w1, 0]]).reshape(-1, 1, 2)
        pts2 = np.float32([[0, 0], [0, h2], [w2, h2], [w2, 0]]).reshape(-1, 1, 2)
        
        pts1_transformed = cv2.perspectiveTransform(pts1, M)
        all_pts = np.concatenate((pts1_transformed, pts2), axis=0)
        
        [x_min, y_min] = np.int32(all_pts.min(axis=0).ravel() - 0.5)
        [x_max, y_max] = np.int32(all_pts.max(axis=0).ravel() + 0.5)
        
        # 5. 이동 변환
        translation = np.array([[1, 0, -x_min], 
                               [0, 1, -y_min], 
                               [0, 0, 1]])
        
        # 6. 워핑
        output_shape = (x_max - x_min, y_max - y_min)
        
        # img1 워핑
        warped1 = cv2.warpPerspective(img1, translation.dot(M), output_shape)
        
        # img2 복사 (블렌딩 없음)
        warped1[-y_min:-y_min+h2, -x_min:-x_min+w2] = img2
        
        print(f"  결과 크기: {output_shape[0]}x{output_shape[1]}")
        
        return warped1
    
    def create_with_blending(self, img1, img2):
        """블렌딩 적용 스티칭"""
        # 기본 스티칭
        result = self.stitch_pair(img1, img2)
        
        if result is None:
            return None
        
        # TODO: 블렌딩 구현
        # - 중첩 영역 찾기
        # - 가중 평균 또는 Multi-band blending
        
        return result
    
    def auto_crop(self, img):
        """자동 크롭 (검은 영역 제거)"""
        # 흑백 변환
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        
        # 이진화
        _, thresh = cv2.threshold(gray, 1, 255, cv2.THRESH_BINARY)
        
        # 윤곽선
        contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, 
                                       cv2.CHAIN_APPROX_SIMPLE)
        
        if not contours:
            return img
        
        # 가장 큰 윤곽선
        largest = max(contours, key=cv2.contourArea)
        
        # 바운딩 박스
        x, y, w, h = cv2.boundingRect(largest)
        
        # 크롭
        cropped = img[y:y+h, x:x+w]
        
        print(f"자동 크롭: {img.shape[1]}x{img.shape[0]} → {w}x{h}")
        
        return cropped


def create_multi_images():
    """여러 이미지 생성 (파노라마용)"""
    os.makedirs('multi_images', exist_ok=True)
    
    # 전체 장면 (넓은 풍경)
    scene = np.ones((400, 2000, 3), dtype=np.uint8) * 180
    
    # 하늘
    scene[:150, :] = [200, 220, 255]
    
    # 땅
    scene[300:, :] = [100, 150, 100]
    
    # 건물들
    buildings = [
        (100, 150, 200, 300, (100, 100, 150)),
        (400, 100, 500, 300, (120, 80, 80)),
        (700, 180, 800, 300, (90, 120, 90)),
        (1000, 120, 1100, 300, (110, 90, 110)),
        (1300, 160, 1400, 300, (80, 100, 120)),
        (1600, 140, 1700, 300, (100, 90, 100)),
    ]
    
    for x1, y1, x2, y2, color in buildings:
        cv2.rectangle(scene, (x1, y1), (x2, y2), color, -1)
        cv2.rectangle(scene, (x1, y1), (x2, y2), (50, 50, 50), 2)
        
        # 창문
        for i in range(2, 5):
            for j in range(3, 8):
                wx, wy = x1 + 15*j, y1 + 20*i
                if wx < x2-10 and wy < y2-10:
                    cv2.rectangle(scene, (wx, wy), (wx+8, wy+12), 
                                (220, 220, 220), -1)
    
    # 5개 이미지로 분할 (30% 중복)
    img_width = 600
    overlap = 180
    
    for i in range(5):
        x_start = i * (img_width - overlap)
        x_end = x_start + img_width
        
        if x_end > scene.shape[1]:
            x_end = scene.shape[1]
            x_start = x_end - img_width
        
        crop = scene[:, x_start:x_end]
        cv2.imwrite(f'multi_images/pano_{i+1}.jpg', crop)
    
    print("다중 이미지 생성: multi_images/ (5개)")


if __name__ == "__main__":
    print("=== 파노라마 생성기 ===\n")
    
    # 다중 이미지 생성
    print("1. 테스트 이미지 생성")
    create_multi_images()
    
    # 파노라마 생성
    print("\n2. 파노라마 생성")
    
    generator = PanoramaGenerator()
    
    # 이미지 로드
    images = []
    for i in range(1, 6):
        img = cv2.imread(f'multi_images/pano_{i}.jpg')
        if img is not None:
            images.append(img)
    
    print(f"로드: {len(images)}개 이미지\n")
    
    # 파노라마 생성
    panorama = generator.create_panorama(images)
    
    if panorama is not None:
        # 자동 크롭
        print("\n3. 자동 크롭")
        cropped = generator.auto_crop(panorama)
        
        # 저장
        cv2.imwrite('panorama_full.jpg', panorama)
        cv2.imwrite('panorama_cropped.jpg', cropped)
        
        print("\n파노라마 생성 완료!")
        print("  - panorama_full.jpg")
        print("  - panorama_cropped.jpg")
        
        # 표시
        h, w = cropped.shape[:2]
        scale = min(1200/w, 600/h)
        resized = cv2.resize(cropped, (int(w*scale), int(h*scale)))
        cv2.imshow('Panorama', resized)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    else:
        print("\n파노라마 생성 실패")