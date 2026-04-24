# stitching_basics.py
import cv2
import numpy as np
import glob


class StitchingBasics:
    """이미지 스티칭 기초"""
    
    def __init__(self):
        # Stitcher 생성 (OpenCV 4.x)
        self.stitcher = cv2.Stitcher_create(cv2.Stitcher_PANORAMA)
    
    def stitch_images(self, images):
        """이미지 스티칭"""
        print(f"스티칭 시작: {len(images)}개 이미지")
        
        # 스티칭 실행
        status, pano = self.stitcher.stitch(images)
        
        if status == cv2.Stitcher_OK:
            print("✓ 스티칭 성공!")
            return pano
        else:
            print(f"✗ 스티칭 실패: {status}")
            if status == cv2.Stitcher_ERR_NEED_MORE_IMGS:
                print("  → 더 많은 이미지가 필요합니다")
            elif status == cv2.Stitcher_ERR_HOMOGRAPHY_EST_FAIL:
                print("  → 호모그래피 계산 실패")
            elif status == cv2.Stitcher_ERR_CAMERA_PARAMS_ADJUST_FAIL:
                print("  → 카메라 파라미터 조정 실패")
            return None
    
    def stitch_from_folder(self, folder_path):
        """폴더에서 이미지 스티칭"""
        # 이미지 파일 찾기
        image_paths = sorted(glob.glob(f"{folder_path}/*.jpg") + 
                           glob.glob(f"{folder_path}/*.png"))
        
        if len(image_paths) < 2:
            print("이미지가 부족합니다 (최소 2개)")
            return None
        
        print(f"발견: {len(image_paths)}개 이미지")
        
        # 이미지 로드
        images = []
        for path in image_paths:
            img = cv2.imread(path)
            if img is not None:
                images.append(img)
        
        # 스티칭
        return self.stitch_images(images)
    
    def create_panorama_samples(self):
        """파노라마 샘플 이미지 생성"""
        import os
        os.makedirs('panorama_samples', exist_ok=True)
        
        # 기본 장면
        scene = np.ones((400, 1200, 3), dtype=np.uint8) * 200
        
        # 객체 배치
        colors = [(255, 0, 0), (0, 255, 0), (0, 0, 255), (255, 255, 0), (255, 0, 255)]
        for i in range(5):
            x = 100 + i * 220
            cv2.rectangle(scene, (x, 100), (x+150, 300), colors[i], -1)
            cv2.putText(scene, f"OBJ {i+1}", (x+20, 220),
                       cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
        
        # 3개 이미지로 분할 (중복 포함)
        for i in range(3):
            x_start = i * 300
            x_end = x_start + 600
            crop = scene[:, x_start:x_end]
            cv2.imwrite(f'panorama_samples/img{i+1}.jpg', crop)
        
        print("샘플 이미지 생성: panorama_samples/")


class ManualStitcher:
    """수동 스티칭"""
    
    def __init__(self):
        self.sift = cv2.SIFT_create()
        self.bf = cv2.BFMatcher(cv2.NORM_L2, crossCheck=False)
    
    def stitch_two_images(self, img1, img2):
        """2개 이미지 스티칭"""
        # 1. 특징 검출
        kp1, des1 = self.sift.detectAndCompute(img1, None)
        kp2, des2 = self.sift.detectAndCompute(img2, None)
        
        print(f"특징점: img1={len(kp1)}, img2={len(kp2)}")
        
        # 2. 매칭
        matches = self.bf.knnMatch(des1, des2, k=2)
        
        # Lowe's ratio test
        good = []
        for m, n in matches:
            if m.distance < 0.75 * n.distance:
                good.append(m)
        
        print(f"좋은 매칭: {len(good)}")
        
        if len(good) < 4:
            print("매칭 부족")
            return None
        
        # 3. 호모그래피
        src_pts = np.float32([kp1[m.queryIdx].pt for m in good]).reshape(-1, 1, 2)
        dst_pts = np.float32([kp2[m.trainIdx].pt for m in good]).reshape(-1, 1, 2)
        
        M, mask = cv2.findHomography(src_pts, dst_pts, cv2.RANSAC, 5.0)
        
        # 4. 워핑
        h1, w1 = img1.shape[:2]
        h2, w2 = img2.shape[:2]
        
        # 결과 크기 계산
        pts1 = np.float32([[0, 0], [0, h1], [w1, h1], [w1, 0]]).reshape(-1, 1, 2)
        pts2 = np.float32([[0, 0], [0, h2], [w2, h2], [w2, 0]]).reshape(-1, 1, 2)
        
        pts1_ = cv2.perspectiveTransform(pts1, M)
        pts = np.concatenate((pts1_, pts2), axis=0)
        
        [x_min, y_min] = np.int32(pts.min(axis=0).ravel() - 0.5)
        [x_max, y_max] = np.int32(pts.max(axis=0).ravel() + 0.5)
        
        # 이동 행렬
        H_translation = np.array([[1, 0, -x_min], [0, 1, -y_min], [0, 0, 1]])
        
        # 워핑
        output_img = cv2.warpPerspective(img1, H_translation.dot(M), 
                                        (x_max - x_min, y_max - y_min))
        
        # img2 복사
        output_img[-y_min:-y_min+h2, -x_min:-x_min+w2] = img2
        
        return output_img


if __name__ == "__main__":
    print("=== 이미지 스티칭 기초 ===\n")
    
    stitcher = StitchingBasics()
    
    # 샘플 생성
    print("1. 샘플 이미지 생성")
    stitcher.create_panorama_samples()
    
    # OpenCV Stitcher
    print("\n2. OpenCV Stitcher")
    pano = stitcher.stitch_from_folder('panorama_samples')
    
    if pano is not None:
        cv2.imwrite('panorama_result.jpg', pano)
        print("파노라마 저장: panorama_result.jpg")
        
        # 크기 축소 표시
        h, w = pano.shape[:2]
        scale = 800 / w
        resized = cv2.resize(pano, (int(w*scale), int(h*scale)))
        cv2.imshow('Panorama', resized)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    
    # 수동 스티칭
    print("\n3. 수동 스티칭")
    manual = ManualStitcher()
    
    img1 = cv2.imread('panorama_samples/img1.jpg')
    img2 = cv2.imread('panorama_samples/img2.jpg')
    
    if img1 is not None and img2 is not None:
        result = manual.stitch_two_images(img1, img2)
        
        if result is not None:
            cv2.imwrite('manual_stitch.jpg', result)
            print("수동 스티칭 저장: manual_stitch.jpg")