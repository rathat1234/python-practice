# blur_filters.py
import cv2
import numpy as np
import os

class BlurFilters:
    """다양한 블러 필터 클래스"""
    
    def __init__(self, image_path):
        self.image = cv2.imread(image_path)
        if self.image is None:
            raise ValueError(f"이미지를 불러올 수 없습니다: {image_path}")
        print(f"이미지 로드: {image_path}")
    
    def gaussian_blur(self, kernel_size=5, sigma=0):
        """가우시안 블러"""
        if kernel_size % 2 == 0:
            kernel_size += 1  # 홀수로 변환
        
        blurred = cv2.GaussianBlur(self.image, (kernel_size, kernel_size), sigma)
        print(f"Gaussian Blur 적용: kernel={kernel_size}, sigma={sigma}")
        return blurred
    
    def median_blur(self, kernel_size=5):
        """중간값 블러"""
        if kernel_size % 2 == 0:
            kernel_size += 1
        
        blurred = cv2.medianBlur(self.image, kernel_size)
        print(f"Median Blur 적용: kernel={kernel_size}")
        return blurred
    
    def bilateral_filter(self, d=9, sigma_color=75, sigma_space=75):
        """양방향 필터"""
        blurred = cv2.bilateralFilter(self.image, d, sigma_color, sigma_space)
        print(f"Bilateral Filter 적용: d={d}, σ_color={sigma_color}, σ_space={sigma_space}")
        return blurred
    
    def average_blur(self, kernel_size=5):
        """평균 블러 (간단한 블러)"""
        kernel = np.ones((kernel_size, kernel_size), np.float32) / (kernel_size**2)
        blurred = cv2.filter2D(self.image, -1, kernel)
        print(f"Average Blur 적용: kernel={kernel_size}")
        return blurred
    
    def compare_all_blurs(self, kernel_size=7):
        """모든 블러 필터 비교"""
        results = {}
        
        # 원본
        results['original'] = self.image
        
        # Gaussian
        results['gaussian'] = self.gaussian_blur(kernel_size)
        
        # Median
        results['median'] = self.median_blur(kernel_size)
        
        # Bilateral
        results['bilateral'] = self.bilateral_filter(d=kernel_size)
        
        # Average
        results['average'] = self.average_blur(kernel_size)
        
        return results
    
    def create_comparison_grid(self, results):
        """비교 그리드 생성"""
        h, w = self.image.shape[:2]
        
        # 2x3 그리드
        grid = np.zeros((h*2, w*3, 3), dtype=np.uint8)
        
        positions = [
            ('original', 0, 0),
            ('gaussian', 0, 1),
            ('median', 0, 2),
            ('bilateral', 1, 0),
            ('average', 1, 1),
        ]
        
        for name, row, col in positions:
            if name in results:
                y = row * h
                x = col * w
                grid[y:y+h, x:x+w] = results[name]
                
                # 라벨 추가
                cv2.putText(grid, name.upper(), (x+10, y+30),
                           cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        
        return grid
    
    @staticmethod
    def add_noise(image, noise_type='gaussian', amount=0.02):
        """이미지에 노이즈 추가 (테스트용)"""
        noisy = image.copy()
        
        if noise_type == 'gaussian':
            # 가우시안 노이즈
            row, col, ch = image.shape
            mean = 0
            sigma = amount * 255
            gauss = np.random.normal(mean, sigma, (row, col, ch))
            noisy = np.clip(image + gauss, 0, 255).astype(np.uint8)
        
        elif noise_type == 'salt_pepper':
            # Salt & Pepper 노이즈
            s_vs_p = 0.5
            out = image.copy()
            
            # Salt
            num_salt = np.ceil(amount * image.size * s_vs_p)
            coords = [np.random.randint(0, i - 1, int(num_salt))
                     for i in image.shape]
            out[coords[0], coords[1], :] = 255
            
            # Pepper
            num_pepper = np.ceil(amount * image.size * (1. - s_vs_p))
            coords = [np.random.randint(0, i - 1, int(num_pepper))
                     for i in image.shape]
            out[coords[0], coords[1], :] = 0
            noisy = out
        
        print(f"{noise_type} 노이즈 추가: amount={amount}")
        return noisy
    
    @staticmethod
    def measure_blur_quality(original, blurred):
        """블러 품질 측정 (간단한 지표)"""
        # 라플라시안 분산 (높을수록 선명)
        gray_original = cv2.cvtColor(original, cv2.COLOR_BGR2GRAY)
        gray_blurred = cv2.cvtColor(blurred, cv2.COLOR_BGR2GRAY)
        
        laplacian_orig = cv2.Laplacian(gray_original, cv2.CV_64F).var()
        laplacian_blur = cv2.Laplacian(gray_blurred, cv2.CV_64F).var()
        
        return {
            'original_sharpness': laplacian_orig,
            'blurred_sharpness': laplacian_blur,
            'blur_ratio': laplacian_orig / laplacian_blur if laplacian_blur > 0 else 0
        }


# 테스트 코드
if __name__ == "__main__":
    print("=== 블러 필터 테스트 ===\n")
    
    # 테스트 이미지 확인
    if not os.path.exists('sample_gradient.jpg'):
        print("샘플 이미지 생성 중...")
        from image_loader import ImageLoader
        ImageLoader.create_sample_images()
    
    # 1. 기본 블러 비교
    print("1. 다양한 블러 필터 비교")
    blur = BlurFilters('sample_gradient.jpg')
    
    results = blur.compare_all_blurs(kernel_size=9)
    
    # 비교 그리드 생성
    grid = blur.create_comparison_grid(results)
    cv2.imwrite('blur_comparison.jpg', grid)
    print("비교 이미지 저장: blur_comparison.jpg\n")
    
    # 2. 노이즈 제거 테스트
    print("2. 노이즈 제거 테스트")
    
    # Gaussian 노이즈
    noisy_gaussian = BlurFilters.add_noise(blur.image, 'gaussian', amount=0.03)
    cv2.imwrite('noisy_gaussian.jpg', noisy_gaussian)
    
    blur_noisy_g = BlurFilters('noisy_gaussian.jpg')
    denoised_g_gaussian = blur_noisy_g.gaussian_blur(kernel_size=5)
    denoised_g_bilateral = blur_noisy_g.bilateral_filter(d=9, sigma_color=75, sigma_space=75)
    
    cv2.imwrite('denoised_gaussian_blur.jpg', denoised_g_gaussian)
    cv2.imwrite('denoised_bilateral.jpg', denoised_g_bilateral)
    
    # Salt & Pepper 노이즈
    noisy_sp = BlurFilters.add_noise(blur.image, 'salt_pepper', amount=0.02)
    cv2.imwrite('noisy_salt_pepper.jpg', noisy_sp)
    
    blur_noisy_sp = BlurFilters('noisy_salt_pepper.jpg')
    denoised_sp_median = blur_noisy_sp.median_blur(kernel_size=5)
    
    cv2.imwrite('denoised_median.jpg', denoised_sp_median)
    
    print("\n3. 블러 품질 측정")
    # Gaussian 노이즈 제거 품질
    quality_gaussian = BlurFilters.measure_blur_quality(blur.image, denoised_g_gaussian)
    quality_bilateral = BlurFilters.measure_blur_quality(blur.image, denoised_g_bilateral)
    
    print("\nGaussian 노이즈 제거:")
    print(f"  Gaussian Blur - 블러 비율: {quality_gaussian['blur_ratio']:.2f}")
    print(f"  Bilateral Filter - 블러 비율: {quality_bilateral['blur_ratio']:.2f}")
    print("  → 비율이 낮을수록 원본에 가까움")
    
    # 4. 다양한 kernel 크기 비교
    print("\n4. Kernel 크기별 비교")
    kernel_sizes = [3, 7, 11, 15]
    
    for k_size in kernel_sizes:
        gaussian_k = blur.gaussian_blur(kernel_size=k_size)
        cv2.imwrite(f'gaussian_k{k_size}.jpg', gaussian_k)
    
    print("\n블러 필터 테스트 완료! ✅")