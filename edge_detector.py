# edge_detector.py
import cv2
import numpy as np
import os

class EdgeDetector:
    """엣지 검출 및 샤프닝 클래스"""
    
    def __init__(self, image_path):
        self.image = cv2.imread(image_path)
        if self.image is None:
            raise ValueError(f"이미지를 불러올 수 없습니다: {image_path}")
        
        # 흑백 변환 (엣지 검출은 보통 흑백에서)
        self.gray = cv2.cvtColor(self.image, cv2.COLOR_BGR2GRAY)
        print(f"이미지 로드: {image_path}")
    
    def sharpen(self, strength=1.0):
        """샤프닝 필터"""
        # 샤프닝 커널
        kernel = np.array([
            [0, -1, 0],
            [-1, 5, -1],
            [0, -1, 0]
        ]) * strength
        
        # 중앙값 조정
        kernel[1, 1] = 4 + strength
        
        sharpened = cv2.filter2D(self.image, -1, kernel)
        print(f"Sharpening 적용: strength={strength}")
        return sharpened
    
    def unsharp_mask(self, sigma=1.0, strength=1.5):
        """언샤프 마스크 (고급 샤프닝)"""
        # 블러 적용
        blurred = cv2.GaussianBlur(self.image, (0, 0), sigma)
        
        # 원본 - 블러 = 디테일
        # 원본 + (디테일 * strength) = 샤프
        sharpened = cv2.addWeighted(self.image, 1.0 + strength, blurred, -strength, 0)
        
        print(f"Unsharp Mask 적용: sigma={sigma}, strength={strength}")
        return sharpened
    
    def sobel_edge(self, ksize=3):
        """Sobel 엣지 검출"""
        # X 방향
        sobelx = cv2.Sobel(self.gray, cv2.CV_64F, 1, 0, ksize=ksize)
        sobelx = np.absolute(sobelx)
        sobelx = np.uint8(np.clip(sobelx, 0, 255))
        
        # Y 방향
        sobely = cv2.Sobel(self.gray, cv2.CV_64F, 0, 1, ksize=ksize)
        sobely = np.absolute(sobely)
        sobely = np.uint8(np.clip(sobely, 0, 255))
        
        # 결합
        sobel = cv2.magnitude(sobelx.astype(np.float64), sobely.astype(np.float64))
        sobel = np.uint8(np.clip(sobel, 0, 255))
        
        print(f"Sobel 엣지 검출: ksize={ksize}")
        return sobelx, sobely, sobel
    
    def laplacian_edge(self, ksize=3):
        """Laplacian 엣지 검출"""
        laplacian = cv2.Laplacian(self.gray, cv2.CV_64F, ksize=ksize)
        laplacian = np.absolute(laplacian)
        laplacian = np.uint8(np.clip(laplacian, 0, 255))
        
        print(f"Laplacian 엣지 검출: ksize={ksize}")
        return laplacian
    
    def canny_edge(self, threshold1=50, threshold2=150, aperture_size=3):
        """Canny 엣지 검출 (가장 강력!)"""
        # 노이즈 제거를 위한 블러 (선택사항)
        blurred = cv2.GaussianBlur(self.gray, (5, 5), 0)
        
        edges = cv2.Canny(blurred, threshold1, threshold2, apertureSize=aperture_size)
        
        print(f"Canny 엣지 검출: t1={threshold1}, t2={threshold2}")
        return edges
    
    def auto_canny(self, sigma=0.33):
        """자동 임계값 Canny (추천!)"""
        # 중간값 기반 자동 임계값 계산
        median = np.median(self.gray)
        
        lower = int(max(0, (1.0 - sigma) * median))
        upper = int(min(255, (1.0 + sigma) * median))
        
        edges = cv2.Canny(self.gray, lower, upper)
        
        print(f"Auto Canny: lower={lower}, upper={upper}")
        return edges
    
    def compare_all_edges(self):
        """모든 엣지 검출 방법 비교"""
        results = {}
        
        # 원본 (흑백)
        results['original'] = self.gray
        
        # Sobel
        _, _, sobel = self.sobel_edge(ksize=3)
        results['sobel'] = sobel
        
        # Laplacian
        laplacian = self.laplacian_edge(ksize=3)
        results['laplacian'] = laplacian
        
        # Canny (수동)
        canny_manual = self.canny_edge(threshold1=50, threshold2=150)
        results['canny_manual'] = canny_manual
        
        # Canny (자동)
        canny_auto = self.auto_canny()
        results['canny_auto'] = canny_auto
        
        return results
    
    def create_edge_comparison(self, results):
        """엣지 검출 비교 그리드"""
        h, w = self.gray.shape
        
        # 2x3 그리드
        grid = np.zeros((h*2, w*3), dtype=np.uint8)
        
        positions = [
            ('original', 0, 0),
            ('sobel', 0, 1),
            ('laplacian', 0, 2),
            ('canny_manual', 1, 0),
            ('canny_auto', 1, 1),
        ]
        
        for name, row, col in positions:
            if name in results:
                y = row * h
                x = col * w
                grid[y:y+h, x:x+w] = results[name]
                
                # 라벨 추가
                cv2.putText(grid, name.upper(), (x+10, y+30),
                           cv2.FONT_HERSHEY_SIMPLEX, 0.5, 255, 1)
        
        return grid
    
    def edge_overlay(self, edges, color=(0, 255, 0)):
        """엣지를 원본 이미지에 오버레이"""
        # 엣지를 컬러로 변환
        edge_color = cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)
        
        # 엣지 부분만 색칠
        mask = edges > 0
        edge_color[mask] = color
        edge_color[~mask] = [0, 0, 0]
        
        # 원본과 합성
        overlay = cv2.addWeighted(self.image, 0.7, edge_color, 0.3, 0)
        
        return overlay
    
    @staticmethod
    def find_optimal_canny_threshold(image_path):
        """최적의 Canny 임계값 찾기"""
        img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
        if img is None:
            return None
        
        # 여러 임계값 조합 시도
        threshold_pairs = [
            (30, 90),
            (50, 150),
            (100, 200),
            (150, 250),
        ]
        
        results = []
        for t1, t2 in threshold_pairs:
            edges = cv2.Canny(img, t1, t2)
            edge_pixels = cv2.countNonZero(edges)
            results.append({
                't1': t1,
                't2': t2,
                'edge_pixels': edge_pixels,
                'edge_ratio': edge_pixels / img.size
            })
        
        return results


# 테스트 코드
if __name__ == "__main__":
    print("=== 엣지 검출기 테스트 ===\n")
    
    # 테스트 이미지 확인
    if not os.path.exists('sample_gradient.jpg'):
        from image_loader import ImageLoader
        ImageLoader.create_sample_images()
    
    # 1. 샤프닝 테스트
    print("1. 샤프닝 테스트")
    detector = EdgeDetector('sample_colorbar.jpg')
    
    sharp1 = detector.sharpen(strength=1.0)
    cv2.imwrite('sharpened_1.0.jpg', sharp1)
    
    sharp2 = detector.sharpen(strength=2.0)
    cv2.imwrite('sharpened_2.0.jpg', sharp2)
    
    unsharp = detector.unsharp_mask(sigma=1.0, strength=1.5)
    cv2.imwrite('unsharp_mask.jpg', unsharp)
    
    # 2. 개별 엣지 검출
    print("\n2. 개별 엣지 검출")
    
    # Sobel
    sobelx, sobely, sobel_combined = detector.sobel_edge(ksize=3)
    cv2.imwrite('edge_sobel_x.jpg', sobelx)
    cv2.imwrite('edge_sobel_y.jpg', sobely)
    cv2.imwrite('edge_sobel_combined.jpg', sobel_combined)
    
    # Laplacian
    laplacian = detector.laplacian_edge(ksize=3)
    cv2.imwrite('edge_laplacian.jpg', laplacian)
    
    # Canny
    canny = detector.canny_edge(threshold1=50, threshold2=150)
    cv2.imwrite('edge_canny.jpg', canny)
    
    # Auto Canny
    canny_auto = detector.auto_canny()
    cv2.imwrite('edge_canny_auto.jpg', canny_auto)
    
    # 3. 엣지 검출 비교
    print("\n3. 모든 엣지 검출 방법 비교")
    results = detector.compare_all_edges()
    grid = detector.create_edge_comparison(results)
    cv2.imwrite('edge_comparison.jpg', grid)
    
    # 4. 엣지 오버레이
    print("\n4. 엣지 오버레이")
    overlay_green = detector.edge_overlay(canny_auto, color=(0, 255, 0))
    cv2.imwrite('edge_overlay_green.jpg', overlay_green)
    
    overlay_red = detector.edge_overlay(canny_auto, color=(0, 0, 255))
    cv2.imwrite('edge_overlay_red.jpg', overlay_red)
    
    # 5. 최적 임계값 찾기
    print("\n5. Canny 최적 임계값 분석")
    optimal_results = EdgeDetector.find_optimal_canny_threshold('sample_colorbar.jpg')
    
    print("\n임계값별 엣지 검출 비율:")
    for result in optimal_results:
        print(f"  ({result['t1']}, {result['t2']}): "
              f"{result['edge_ratio']*100:.2f}% ({result['edge_pixels']:,} pixels)")
    
    # 6. 다양한 이미지로 테스트
    print("\n6. 샘플 이미지별 엣지 검출")
    sample_images = ['sample_gradient.jpg', 'sample_checkerboard.jpg']
    
    for img_path in sample_images:
        if os.path.exists(img_path):
            det = EdgeDetector(img_path)
            edges = det.auto_canny()
            
            basename = os.path.splitext(img_path)[0]
            cv2.imwrite(f'{basename}_edges.jpg', edges)
    
    print("\n엣지 검출 테스트 완료! ✅")